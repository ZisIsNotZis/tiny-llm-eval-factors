# Deployment brief 1.0.0

The offline BFCL brief compares eight combinations of prompt caching and tool budgets across two quantization files. The second example measures how rescoring changes the Granite ranking.

Run `python3 build_brief.py` from the repository root. Each vector in `assets/budget-scores.json` holds one bit per task, ordered lexicographically by BFCL v4 multi_turn_base ID. One means the official checker passed the entire task. Keys identify the UD file (Q2 or Q4), prompt cache setting and batch cap. Scores come from fixed historical GPU traces replayed with hard stops. The Live example uses the existing a13 audit of the same outputs under both rules.

This release reproduces the arithmetic from outcomes. It omits raw conversations, model files and inference services. The legacy report has its own reproduction environment and is unchanged.
