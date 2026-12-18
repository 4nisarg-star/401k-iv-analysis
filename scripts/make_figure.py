"""Plot the three 401(k) estimates (point estimate and 95% CI) from the notebook results."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# (label, estimate, robust SE) copied from notebooks/401k-iv-analysis.ipynb
rows = [
    ("OLS (with controls)", 11964.978, 1992.740),
    ("IV / 2SLS (with controls)", 6621.339, 2447.096),
    ("IV / 2SLS (no controls)", 27763.110, 1984.885),
]
fig, ax = plt.subplots(figsize=(8, 3.4))
for i, (lab, b, se) in enumerate(rows):
    ax.errorbar(b, i, xerr=1.96 * se, fmt="o", color="#b3282d", capsize=4)
    ax.text(b, i + 0.22, f"${b:,.0f}", ha="center", fontsize=9)
ax.set_yticks(range(len(rows)), [r[0] for r in rows])
ax.invert_yaxis()
ax.axvline(0, color="#888", lw=0.8)
ax.set_xlabel("Effect of 401(k) participation on net total financial assets ($), 95% CI")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.tight_layout()
out = Path(__file__).resolve().parent.parent / "docs" / "estimates.png"
fig.savefig(out, dpi=150)
print("wrote", out)
