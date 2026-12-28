import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import brier_score_loss
from sklearn.calibration import calibration_curve

# 1. Load saved artifact and active Week 6 cohort
bundle = joblib.load("engagewise_w6_logreg_artifact.joblib")
pipe = bundle["pipeline"]
features = bundle["features"]

df_w6 = pd.read_csv("Processed/ddd_2014j_w6_clean.csv")
active = df_w6[df_w6["unregistered_by_cutoff"] == 0].copy()

y_true = active["is_withdrawn"].astype(int)
y_prob = pipe.predict_proba(active[features])[:, 1]

# 2. Brier score (0 = perfect, lower is better)
brier = brier_score_loss(y_true, y_prob)
print(f"Brier Score (ddd_2014j W6, active n={len(active)}): {brier:.4f}")

# 3. Reliability curve (binned predicted vs. observed withdrawal rate)
prob_true, prob_pred = calibration_curve(y_true, y_prob, n_bins=8, strategy="quantile")

plt.figure(figsize=(6, 5))
plt.plot([0, 1], [0, 1], linestyle="--", color="gray", label="Perfect calibration")
plt.plot(prob_pred, prob_true, marker="o", linewidth=2, label=f"Balanced LogReg (Brier={brier:.3f})")
plt.xlabel("Mean Predicted Withdrawal Probability")
plt.ylabel("Observed Withdrawal Rate")
plt.title("Calibration Curve — ddd_2014j Week 6 (Active Learners)")
plt.legend(loc="upper left")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("calibration_curve_w6.png", dpi=150)
plt.show()