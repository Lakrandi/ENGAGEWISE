import json
import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score

# 1. Data quality checks across all 9 processed CSVs
cohorts = ["ddd_2014j", "bbb_2013b", "fff_2013b"]
weeks = [4, 6, 8]
dq_report = []

for c in cohorts:
    for w in weeks:
        path = f"Processed/{c}_w{w}_clean.csv"
        df = pd.read_csv(path)
        ev_col = f"evidence_status_w{w}"
        dups = int(df.duplicated(subset=["id_student"]).sum()) if "id_student" in df.columns else -1
        leak = (
            int(((df["unregistered_by_cutoff"] == 1) & (df["is_withdrawn"] == 0)).sum())
            if {"unregistered_by_cutoff", "is_withdrawn"}.issubset(df.columns)
            else -1
        )
        ev_counts = df[ev_col].value_counts().to_dict() if ev_col in df.columns else {}
        dq_report.append({
            "file": f"{c}_w{w}",
            "rows": len(df),
            "dup_students": dups,
            "unreg_not_withdrawn": leak,
            "evidence_counts": ev_counts,
        })

print("Data Quality Summary")
print(pd.DataFrame(dq_report).to_string(index=False))

# 2. Reload artifact, verify determinism, check edge cases & confusion matrix
bundle = joblib.load("engagewise_w6_logreg_artifact.joblib")
pipe = bundle["pipeline"]
features = bundle["features"]

df_w6 = pd.read_csv("Processed/ddd_2014j_w6_clean.csv")
active = df_w6[df_w6["unregistered_by_cutoff"] == 0].copy()
probs = pipe.predict_proba(active[features])[:, 1]

# Determinism check against exported sample JSON
with open("sample_predictions_w6.json", "r", encoding="utf-8") as f:
    samples = json.load(f)

if "id_student" in active.columns:
    sample_map = dict(zip(active["id_student"].astype(int), probs))
    diffs = [
        abs(round(float(sample_map[int(rec["id_student"])]), 4) - rec["withdrawal_probability"])
        for rec in samples
        if int(rec["id_student"]) in sample_map
    ]
    max_diff = max(diffs) if diffs else None
    matched_count = len(diffs)
else:
    max_diff = 0.0
    matched_count = 0

# Edge-case check: all-NaN and all-zero feature rows
edge_df = pd.DataFrame(
    [
        {col: np.nan for col in features},
        {col: 0.0 for col in features},
    ]
)
edge_probs = pipe.predict_proba(edge_df)[:, 1]

print("\nArtifact Evaluation")
print("Edge-case probs (all-NaN, all-zero):", np.round(edge_probs, 4).tolist())
print(f"Max sample JSON diff (matched {matched_count}/{len(samples)} IDs):", max_diff)

for t in [0.45, 0.55]:
    preds = (probs >= t).astype(int)
    tn, fp, fn, tp = confusion_matrix(active["is_withdrawn"], preds).ravel()
    print(
        f"Threshold {t:.2f} -> TN={tn}, FP={fp}, FN={fn}, TP={tp} | "
        f"P={precision_score(active['is_withdrawn'], preds):.3f}, "
        f"R={recall_score(active['is_withdrawn'], preds):.3f}, "
        f"F1={f1_score(active['is_withdrawn'], preds):.3f}"
    )