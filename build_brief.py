"""Recompute the two deployment examples using only Python's standard library."""
from pathlib import Path
import json

root = Path(__file__).resolve().parent
scores = json.loads((root / 'assets/budget-scores.json').read_text())
audit = next(root.glob('docs/subprojects/a13-*/audits/official_vs_homegrown.json'))
files = json.loads(audit.read_text())['per_file']
rows = []
for cache in ('on', 'off'):
    for key in ('2', '4', '6', 'full'):
        a, b = (scores[f'{q}_{cache}'][key] for q in (2, 4))
        if len(a) != 200 or len(b) != 200 or set(a+b) - set('01'):
            raise ValueError('invalid score vector')
        x, y = a.count('1'), b.count('1')
        rows.append(f'<tr><td>{cache}</td><td>{key}</td><td>{x}</td><td>{y}</td>'
                    f'<td><b>{(y-x)/2:+g} pp</b><i style="width:{(y-x)*2}%"></i></td></tr>')
assert [scores[f'{q}_on'][k].count('1') for k in ('4','full') for q in (2,4)] == [9,12,20,58]

def gap(rule, multiple_only=False):
    def total(q):
        cells = files[f'm8-gr3b-q{q}.jsonl']
        assert sum(x['n'] for x in cells.values()) == 2251
        return sum(x[('home' if multiple_only and k!='live_multiple' else rule)+'_correct']
                   for k,x in cells.items())
    return total(3)-total(2)

old, new, mixed = gap('home'), gap('official'), gap('official', True)
assert (old,new,mixed) == (-132,308,227)
html = f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>When does Q4 help? · BFCL deployment brief</title>
<style>
body{{font:17px/1.5 system-ui,sans-serif;background:#f7f6f0;color:#183239;max-width:820px;margin:3vw auto;padding:0 4vw}}
header,small,b{{color:#08675c}}header{{border-bottom:2px solid;padding:10px 0;letter-spacing:.1em;font-size:14px;font-weight:700}}
h1,h2{{line-height:1.12}}h1{{font-size:clamp(30px,5vw,46px);margin-bottom:14px}}
table{{background:white;width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}}
td,th{{padding:5px 2%;border-bottom:1px solid #d3ddd8;text-align:left}}th{{background:#183239;color:white}}
td:last-child{{width:37%}}i{{display:block;height:5px;background:#08796b}}tr:nth-child(5){{border-top:2px solid #879c9a}}
@media(max-width:520px){{td,th{{padding:6px 1%;font-size:14px}}}}
</style>
<header>TINY LLM　 /　 BFCL DEPLOYMENT BRIEF　 ·　 2026</header>
<main><h1>When does Q4 help?</h1>
<p>On 200 multi-turn tasks, Qwen3.5-2B UD Q4_K_XL led Q2_K_XL by <b>19 percentage points</b> with prompt caching. Stop the same traces after four tool batches and the lead falls to <b>1.5 points</b>. Both files then fail over 90% of tasks.</p>
<table><caption>BFCL v4 multi_turn_base · tasks passed out of 200</caption>
<tr><th>Cache</th><th>Cap</th><th>Q2</th><th>Q4</th><th>Q4 − Q2</th></tr>{''.join(rows)}</table>
<p>A batch is one assistant reply containing one or more calls. Numeric caps apply across the task. Full allows up to ten steps per user turn. Truncated runs retain earlier actions and leave later turns empty for the official checker. A model told its limit in advance may adapt.</p>
<h2>Can the scoring rule reverse a choice?</h2>
<p>Yes. Across 2,251 BFCL Live items, Granite 4.1 3B Q3_K_M minus Q2_K went from <b>{old:+d}</b> passes with the legacy scorer to <b>{new:+d}</b> with official scoring on the same outputs. Switching only live_multiple gives <b>{mixed:+d}</b>. Both rules give Q3 643 fewer passes on irrelevant-tool requests.</p>
<p>Match the tool budget, scorer and request mix to your deployment. These results compare specific files. They do not isolate architecture, provider or general reasoning ability.</p>
<h2 lang="zh">如何选型</h2><p lang="zh">先核对整题工具预算。上表每格为同一批 200 题的通过数。开缓存时，四批上限让两档都接近全败，不能据此推断两档等效。单轮选型还要固定判分规则并核对无需调用的比例。结果只适用于所列工件与任务。</p>
<small>Sources · aligned task outcomes in assets/budget-scores.json and the a13 official_vs_homegrown audit. Run python3 build_brief.py in the repository to recompute.</small></main></html>"""
(root/'deployment-brief.html').write_text(html, encoding='utf-8')
print('Q4 minus Q2, cache on: full +19 pp, four batches +1.5 pp. Granite:', old,new)
