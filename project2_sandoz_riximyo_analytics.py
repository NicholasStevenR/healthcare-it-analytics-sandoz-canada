"""
Sandoz Canada – Project 2
Riximyo (rituximab biosimilar) NHL/RA Overall Response Rate SPC Analytics
Seed 231 | XmR + p-chart
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import os

rng = np.random.default_rng(231)
n_pts = 24
months = np.arange(1, n_pts + 1)

BLUE  = "#1F4E79"
ORANGE = "#E36C09"
TEAL  = "#00B0A8"
RED   = "#C00000"
LGREY = "#F2F2F2"

xbar = 184.2; scale = 22
data_xmr = rng.normal(xbar, scale * 0.45, n_pts)
data_xmr = np.clip(data_xmr, xbar - scale * 0.8, xbar + scale * 0.8)
data_xmr[3]  = 264.2
data_xmr[12] = 124.2
data_xmr[20] = 264.8
mr = np.abs(np.diff(data_xmr)); mr_bar = mr.mean(); sigma = mr_bar / 1.128
ucl_xmr = xbar + 3 * sigma; lcl_xmr = xbar - 3 * sigma

pbar = 0.684; n_p = 200
data_p = rng.normal(pbar, 0.018, n_pts)
data_p = np.clip(data_p, pbar - 0.04, pbar + 0.04)
data_p[4]  = 0.574
data_p[13] = 0.784
data_p[21] = 0.594
sigma_p = np.sqrt(pbar * (1 - pbar) / n_p)
ucl_p = pbar + 3 * sigma_p; lcl_p = pbar - 3 * sigma_p

fig, axes = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)

ax1 = axes[0]
ax1.set_facecolor(LGREY)
ax1.plot(months, data_xmr, color=BLUE, marker='o', markersize=4, linewidth=1.4, label='Active Patients')
ax1.axhline(ucl_xmr, color=RED, linestyle='--', linewidth=1.2, label='UCL')
ax1.axhline(lcl_xmr, color=RED, linestyle='--', linewidth=1.2, label='LCL')
ax1.axhline(xbar,    color=TEAL, linestyle='-',  linewidth=1.2, label='Mean')
ooc1 = [3, 12, 20]
ax1.scatter([months[i] for i in ooc1], [data_xmr[i] for i in ooc1], color=ORANGE, zorder=5, s=55, label='OOC')
ax1.set_title("Riximyo Active Patients XmR Chart", fontsize=10, color=BLUE, fontweight='bold')
ax1.set_xlabel("Month", fontsize=9); ax1.set_ylabel("Active Patients", fontsize=9)
ax1.legend(fontsize=7); ax1.grid(True, alpha=0.3)

ax2 = axes[1]
ax2.set_facecolor(LGREY)
ax2.plot(months, data_p, color=BLUE, marker='s', markersize=4, linewidth=1.4, label='Overall Response Rate')
ax2.axhline(ucl_p, color=RED, linestyle='--', linewidth=1.2, label='UCL')
ax2.axhline(lcl_p, color=RED, linestyle='--', linewidth=1.2, label='LCL')
ax2.axhline(pbar,  color=TEAL, linestyle='-',  linewidth=1.2, label='Mean')
ooc2 = [4, 13, 21]
ax2.scatter([months[i] for i in ooc2], [data_p[i] for i in ooc2], color=ORANGE, zorder=5, s=55, label='OOC')
ax2.set_title("Riximyo Overall Response p-Chart", fontsize=10, color=BLUE, fontweight='bold')
ax2.set_xlabel("Month", fontsize=9); ax2.set_ylabel("Overall Response Rate", fontsize=9)
ax2.legend(fontsize=7); ax2.grid(True, alpha=0.3)

plt.tight_layout()
out = os.path.join(os.path.dirname(__file__), "chart_p2.png")
plt.savefig(out, dpi=150, bbox_inches='tight')
plt.close()
print("Saved:", out)
