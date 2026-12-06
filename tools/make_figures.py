"""Build the README figures for the Phnom Penh 2025 LULC study.

All numbers are the published results of the study (Earth Engine app lulcpp2025).
Run: python tools/make_figures.py  (writes images/fig*.png)
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = "images/"
INK = "#1f2a44"
MUTED = "#6b7280"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": "#c9ced6",
                     "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK})

CLASS_COLOURS = {"Water": "#5b9bd5", "Trees/Forest": "#1b4d1b", "Built-up": "#e8352b",
                 "Barren": "#f6cfae", "Cropland/Paddy": "#eef07a", "Grassland": "#7cc242"}


def clean(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


# Figure 1: method framework --------------------------------------------------------------
def framework():
    fig, ax = plt.subplots(figsize=(11, 7.2))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    def box(x, y, w, h, title, body, face, edge):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.2",
                                    fc=face, ec=edge, lw=1.4))
        ax.text(x + w / 2, y + h - 2.6, title, ha="center", va="top", fontsize=11, fontweight="bold", color=INK)
        ax.text(x + w / 2, y + h - (7.4 if title else 2.6), body, ha="center", va="top", fontsize=9, color="#374151", linespacing=1.35)

    def arrow(x1, y1, x2, y2):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="-|>", color="#8a94a6", lw=1.4))

    ax.text(50, 99, "Method framework: LULC Phnom Penh 2025", ha="center", va="top",
            fontsize=15, fontweight="bold", color=INK)

    # Phase 1: data
    ax.text(1, 92, "1  DATA (1 Jan to 31 Dec 2025)", fontsize=10, fontweight="bold", color="#2f5597")
    data = [("Sentinel-2 MSI", "50 scenes, 10 m\noptical bands, indices"),
            ("Sentinel-1 SAR", "VV and VH\nbackscatter"),
            ("Landsat 8/9", "thermal (LST),\ntemporal metrics"),
            ("NASADEM", "elevation\nand slope")]
    for i, (t, b) in enumerate(data):
        box(1 + i * 25, 74, 22.5, 15.5, t, b, "#e8eef8", "#2f5597")

    # Phase 2: features
    ax.text(1, 66, "2  FEATURE STACK", fontsize=10, fontweight="bold", color="#7f6000")
    box(1, 49.5, 97.5, 14, "34 features",
        "spectral bands and indices (NDVI, NDWI, MNDWI, AWEI, NDBI, CIre ...), temporal composites,\nSAR backscatter, land surface temperature, elevation and slope",
        "#fff6dc", "#bf9000")
    for i in range(4):
        arrow(12.25 + i * 25 + 9, 73.5, 12.25 + i * 25 + 9, 65.8)

    # Phase 3: hierarchical classification
    ax.text(1, 43, "3  HIERARCHICAL CLASSIFICATION", fontsize=10, fontweight="bold", color="#1f6f4a")
    box(1, 17, 46, 23.5, "Step A: rule-based water mask",
        "MNDWI > -0.1, NDWI > -0.05, AWEI > -0.1,\nNIR < 0.18 and S1 VV < -10 dB,\nthen a focal mode filter.\nThe SAR rule stops building shadows\nbeing mapped as water.",
        "#e3f4ea", "#1f6f4a")
    box(52.5, 17, 46, 23.5, "Step B: Random Forest (5 classes)",
        "Trees/Forest, Built-up, Barren,\nCropland/Paddy, Grassland\n200 trees, 34 features, seed 42\nRF compared with GBT, CART and SVM",
        "#e3f4ea", "#1f6f4a")
    arrow(38, 49, 38, 41.3)
    arrow(75, 49, 75, 41.3)
    arrow(47.6, 28.5, 51.9, 28.5)
    ax.text(49.75, 30.5, "non-water", ha="center", fontsize=8, color=MUTED)

    # Phase 4: validation
    ax.text(1, 9.5, "4  VALIDATION AND COMPARISON", fontsize=10, fontweight="bold", color="#7030a0")
    box(1, -4, 97.5, 10.5, "",
        "70/30 split (n = 560 / 227), 5-fold CV, hold-out accuracy,\nclassifier comparison, sensor ablation, global product benchmark",
        "#f1e8f8", "#7030a0")
    arrow(75, 16.5, 75, 7.6)
    ax.set_ylim(-6, 100)

    fig.savefig(OUT + "fig1_framework.png", dpi=170, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# Figure 2: accuracy results --------------------------------------------------------------
def accuracy():
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8), gridspec_kw={"width_ratios": [1, 1.15, 1]})

    # (a) classifier comparison
    ax = axes[0]
    names = ["SVM", "CART", "GBT", "Random Forest"]
    hold = [89.87, 90.31, 95.15, 96.48]
    cv = [89.12, 86.91, 92.88, 93.40]
    y = range(len(names))
    for i, (h, c) in enumerate(zip(hold, cv)):
        ax.plot([c, h], [i, i], color="#c9ced6", lw=2, zorder=1)
    ax.scatter(hold, list(y), s=70, color="#2f7d32", label="Hold-out (n = 227)", zorder=3)
    ax.scatter(cv, list(y), s=70, color="#9cc79f", edgecolor="#2f7d32", label="5-fold CV", zorder=2)
    for i, (h, c) in enumerate(zip(hold, cv)):
        ax.text(max(h, c) + 0.3, i, f"{h:.2f}", va="center", fontsize=9, color=INK)
        ax.text(min(h, c) - 0.3, i, f"{c:.2f}", va="center", ha="right", fontsize=9, color=MUTED)
    ax.set_yticks(list(y), names)
    ax.set_xlim(84, 99.5)
    ax.set_xlabel("Overall accuracy (%)")
    ax.set_title("(a) Classifier comparison", loc="left", fontweight="bold", color=INK)
    ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.17), ncol=2, fontsize=8.5, frameon=False)
    clean(ax)

    # (b) global product benchmark
    ax = axes[1]
    prods = ["ESRI Land Cover 2025", "Dynamic World 2025", "ESA WorldCover 2021", "This study (RF)"]
    oa = [50.62, 63.64, 77.05, 96.48]
    cols = ["#c0504d", "#d99a3e", "#4f81bd", "#2f7d32"]
    ax.barh(prods, oa, color=cols, height=0.6)
    for i, v in enumerate(oa):
        gap = "" if i == 3 else f"   ({v - 96.48:+.1f} points)"
        ax.text(v + 1, i, f"{v:.2f}%{gap}", va="center", fontsize=9, color=INK)
    ax.set_xlim(0, 125)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xlabel("Overall accuracy on the same local samples (%)")
    ax.set_title("(b) Benchmark against global products (n = 244)", loc="left", fontweight="bold", color=INK)
    clean(ax)

    # (c) sensor ablation
    ax = axes[2]
    steps = ["A: S2 optical", "B: + temporal", "C: + SAR", "D: full stack"]
    vals = [90.31, 94.71, 96.04, 96.48]
    ax.plot(range(4), vals, color="#2f5597", marker="o", lw=2)
    for i, v in enumerate(vals):
        ax.text(i + (0.12 if i == 0 else 0), v + (0.1 if i == 0 else 0.35), f"{v:.2f}", ha="left" if i == 0 else "center", fontsize=9, color=INK)
    ax.set_xticks(range(4), steps, fontsize=9)
    ax.set_ylim(88, 98)
    ax.set_ylabel("Hold-out OA (%)")
    ax.set_title("(c) Sensor ablation: +6.17 points", loc="left", fontweight="bold", color=INK)
    ax.text(1.5, 89.2, "temporal compositing adds the most (+4.40)", ha="center", fontsize=8.5, color=MUTED)
    clean(ax)

    fig.tight_layout()
    fig.savefig(OUT + "fig2_accuracy_results.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# Figure 3: per-class accuracy and area ---------------------------------------------------
def classes():
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))

    ax = axes[0]
    cls = ["Trees/Forest", "Built-up", "Barren", "Cropland/Paddy", "Grassland"]
    pa = [98.1, 100.0, 90.5, 94.9, 97.9]
    ua = [98.1, 95.8, 97.4, 97.4, 93.9]
    x = range(len(cls))
    yy = list(range(len(cls)))[::-1]
    for yi, p_, u_ in zip(yy, pa, ua):
        ax.plot([min(p_, u_), max(p_, u_)], [yi, yi], color="#c9ced6", lw=2, zorder=1)
    ax.scatter(pa, yy, s=70, color="#2f5597", label="Producer's accuracy", zorder=2)
    ax.scatter(ua, yy, s=70, color="#9db7e0", edgecolor="#2f5597", label="User's accuracy", zorder=3)
    for yi, p_, u_ in zip(yy, pa, ua):
        ax.text(max(p_, u_) + 0.4, yi, f"PA {p_:.1f}  UA {u_:.1f}", va="center", fontsize=8.5, color=MUTED)
    ax.set_yticks(yy, cls, fontsize=9.5)
    ax.set_xlim(88, 106)
    ax.set_xticks([88, 90, 92, 94, 96, 98, 100])
    ax.set_xlabel("Accuracy (%)")
    ax.set_title("(a) Per-class accuracy, hold-out set (water mask: recall 95.1%)", loc="left",
                 fontweight="bold", color=INK, fontsize=11)
    ax.legend(loc="upper center", bbox_to_anchor=(0.4, -0.15), ncol=2, fontsize=8.5, frameon=False)
    clean(ax)

    ax = axes[1]
    area = {"Built-up": 243.24, "Grassland": 150.38, "Trees/Forest": 84.56, "Barren": 82.30,
            "Cropland/Paddy": 78.66, "Water": 54.57}
    names = list(area)[::-1]
    vals = [area[n] for n in names]
    ax.barh(names, vals, color=[CLASS_COLOURS[n] for n in names], edgecolor="#9aa3ad", height=0.62)
    total = sum(area.values())
    for i, v in enumerate(vals):
        ax.text(v + 3, i, f"{v:.1f} km²  ({100 * v / total:.1f}%)", va="center", fontsize=9, color=INK)
    ax.set_xlim(0, 320)
    ax.set_xlabel("Area (km²)")
    ax.set_title(f"(b) Area by class, 2025 (total {total:.2f} km²)", loc="left", fontweight="bold",
                 color=INK, fontsize=11)
    clean(ax)

    fig.tight_layout()
    fig.savefig(OUT + "fig3_classes_area.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    framework()
    accuracy()
    classes()
    print("figures written to", OUT)
