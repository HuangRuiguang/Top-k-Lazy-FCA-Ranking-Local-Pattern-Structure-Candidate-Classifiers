"""Regenerate nine figures from saved results. No model fitting or data downloads."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1] / "results"
OUT = ROOT / "figures"
DATA = {"raisin": "Raisin", "voting": "Voting", "german": "German Credit"}
NAVY, ORANGE, TEAL = "#123770", "#BF501C", "#00776F"
FIXED = "Proposed ranking, shared pool, k = 5"
SD = "Points show means across five splits. Whiskers show one sample standard deviation."


def sample(frame, dataset, column, **keys):
    rows = frame[frame.dataset == dataset]
    for key, value in keys.items():
        rows = rows[rows[key] == value]
    values = rows.set_index("seed")[column].sort_index()
    if list(values.index) != list(range(5)) or not np.isfinite(values).all():
        raise ValueError(f"Expected five distinct splits for {dataset}, {column}, {keys}")
    return values.mean(), values.std(ddof=1)


def panels(title, subtitle, count=3, left=.08):
    fig, axes = plt.subplots(1, count, figsize=(13.6, 6.6), squeeze=False)
    fig.subplots_adjust(left=left, right=.965, top=.73, bottom=.21, wspace=.23)
    fig.text(.045, .905, title, size=23, weight="bold", color=NAVY)
    fig.text(.045, .839, subtitle, size=13, color="#3D526B")
    for ax in axes[0]:
        ax.set_axisbelow(True)
        ax.tick_params(length=0, pad=7, colors="#243B55", labelsize=11)
        for edge in ax.spines.values():
            edge.set_visible(False)
    return fig, axes[0]


def save(fig, name, note):
    fig.text(.045, .045, note, size=11, color="#435770")
    fig.savefig(OUT / (name + ".png"), dpi=200, facecolor="white")
    plt.close(fig)
    print(name)


def dots(name, title, subtitle, labels, get, low=.12, note=SD):
    fig, axes = panels(title, subtitle, left=.205)
    for i, (ax, (d, label)) in enumerate(zip(axes, DATA.items())):
        ax.set_title(label, pad=16, weight="bold", color=NAVY)
        ax.set_xlim(low, 1.16)
        ax.set_xticks(np.arange(.2 if low < .3 else .4, 1.01, .2))
        ax.grid(axis="x", color="#DBE3EE")
        ax.set_yticks(range(len(labels)), labels if not i else [""] * len(labels))
        ax.set_ylim(len(labels)-.45, -.55)
        for j, key in enumerate(labels):
            result = get(d, key)
            if result is None:
                ax.text(.65, j, "Not applicable", ha="center", va="center", color="#63778C")
                continue
            mean, std = result
            color = NAVY if j == 0 else (ORANGE if j % 2 else TEAL)
            ax.errorbar(mean, j, xerr=std, fmt="o", ms=9, lw=2, capsize=4, color=color)
            ax.text(1.15, j, f"{mean:.3f}", va="center", ha="right", color=color, weight="bold")
    save(fig, name, note)


def bars(name, title, subtitle, groups, note):
    fig, axes = panels(title, subtitle, len(groups))
    for ax, (label, values, limit, suffix, digits) in zip(axes, groups):
        ax.set_title(label, pad=15, color=NAVY, weight="bold")
        ax.grid(axis="y", color="#E0E7EF")
        ax.set_ylim(0, limit)
        ax.set_xticks(range(3), DATA.values())
        rects = ax.bar(range(3), values, width=.52, color=[NAVY, TEAL, ORANGE])
        ax.bar_label(rects, labels=[f"{v:.{digits}f}{suffix}" for v in values],
                     padding=6, fontsize=12, color=NAVY, weight="bold")
    save(fig, name, note)


def main():
    OUT.mkdir(exist_ok=True)
    m = pd.read_csv(ROOT / "full_grouped/metrics.csv")
    fixed = m[(m.pool == "shared") & (m.k == 5)]
    baselines = {"Lazy FCA": None, "Logistic regression": "logistic",
                 "Decision tree": "tree", "kNN": "knn", "Random forest": "forest"}
    dots("baseline_comparison", "Classification performance", "Test Macro-F1 after validation selection",
         baselines, lambda d, key: sample(m[m.selected] if key == "Lazy FCA" else
         m[m.method == baselines[key]], d, "macro_f1"), .35)

    pools = {f"{rank.title()}, {label}": (rank, pool)
             for rank in ["hybrid", "proposed"]
             for label, pool in [("shared", "shared"), ("per class", "per_class")]}
    dots("candidate_pool_comparison", "Shared and per-class selection",
         "Test Macro-F1 with a total budget of ten rules per query", pools,
         lambda d, key: sample(m, d, "macro_f1", k=10, method=pools[key][0], pool=pools[key][1]))

    stability = pd.read_csv(ROOT / "stability/summary.csv")
    stable = stability[stability.method == "proposed"].set_index("dataset").loc[list(DATA)]
    bars("ranking_stability", "Ranking and rule-set stability",
         "Proposed ranking across five training pools and ten fixed queries per dataset",
         [("Spearman correlation of scores", stable.score_spearman, 1.12, "", 3),
          ("Jaccard similarity of top-five sets", stable.top5_jaccard, 1.12, "", 3)],
         "Spearman compares candidates common to both pools. Jaccard measures how many selected rules the two sets share.")

    abst = pd.read_csv(ROOT / "extensions/abstention.csv").query("unknown == 'omit'")
    fig, axes = panels("Abstention and predictive performance", FIXED + ". Each point averages five splits.")
    policies = [("none", "None"), ("weak", "Weak"), ("weak_conflict", "Weak or conflicting")]
    for ax, (d, label) in zip(axes, DATA.items()):
        ax.set_title(label, weight="bold", color=NAVY, pad=13)
        ax.grid(color="#DFE6EF")
        ax.set(xlim=(-2, 48), ylim=(.43, 1.0), xlabel="Abstention rate (%)")
        for (key, text), color in zip(policies, [NAVY, TEAL, ORANGE]):
            rate = 100 * (1 - sample(abst, d, "coverage", policy=key)[0])
            f1 = sample(abst, d, "accepted_macro_f1", policy=key)[0]
            ax.scatter(rate, f1, s=90, color=color, label=text)
    axes[0].set_ylabel("Macro-F1 on accepted cases")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center",
               bbox_to_anchor=(.5,.073), ncol=3, frameon=False)
    save(fig, "abstention_analysis", "Each policy accepts a different subset of test cases. The main Voting representation omits unknown votes.")

    bench = pd.read_json(ROOT / "benchmark.json")
    groups = bench.groupby("dataset")
    if not (groups.query_id.nunique().reindex(list(DATA)) == 5).all() or not (bench.train_size == 100).all():
        raise ValueError("Check benchmark sample sizes before plotting.")
    speed = (bench.reference_seconds / bench.vectorized_seconds).groupby(bench.dataset).median()
    bars("computational_speedup", "Vectorized coverage computation",
         "Median speedup over the reference implementation", [("Speedup factor", speed.loc[list(DATA)], 18, "×", 2)],
         "Each dataset uses 100 training records and five queries. This benchmark measures candidate generation only.")

    limits = pd.read_csv(ROOT / "extensions/constraints.csv").query("unknown == 'omit'")
    variants = {"No constraint": "unconstrained", "Width ≤ 0.25": "width_025",
                "At most 5 attributes": "token_cap_5"}
    def constraint(d, key):
        if (d, variants[key]) in {("raisin", "token_cap_5"), ("voting", "width_025")}:
            return None
        return sample(limits, d, "macro_f1", variant=variants[key])
    dots("description_constraints", "Limits on rule descriptions", FIXED + ". Test Macro-F1.",
         variants, constraint, note="The attribute limit applies to categorical conditions. Points and whiskers show the mean and sample SD over five splits.")

    variants = {"Proposed score": "proposed", "No complexity penalty": "no_complexity",
                "No diversity penalty": "no_diversity"}
    dots("ablation_study", "Removing each ranking penalty", "Test Macro-F1 with a shared pool and k = 5",
         variants, lambda d, key: sample(fixed, d, "macro_f1", method=variants[key]), .35)

    tree = pd.read_csv(ROOT / "compactness/tree_paths.csv")
    prop = fixed[fixed.method == "proposed"]
    unpruned = m[(m.method == "confidence") & (m.k == 0) & (m.pool == "shared")]
    fig, (ax,) = panels("Rules retained per prediction", "Mean counts across five splits", 1)
    y = np.arange(len(DATA))
    for offset, frame, label, color in [
        (-.18, unpruned, "All candidates", NAVY),
        (.18, prop, "Proposed, shared pool, k = 5", TEAL),
    ]:
        counts = [sample(frame, d, "rules")[0] for d in DATA]
        rects = ax.barh(y + offset, counts, height=.28, color=color, label=label)
        ax.bar_label(rects, labels=[f"{v:.3f}".rstrip("0").rstrip(".") for v in counts],
                     padding=7, fontsize=12, color=NAVY)
    ax.set_yticks(y, DATA.values())
    ax.invert_yaxis()
    ax.set_xlim(0, 680)
    ax.grid(axis="x", color="#E0E7EF")
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1), ncol=2, frameon=False)
    fig.subplots_adjust(left=.15)
    save(fig, "candidate_counts", "The budget limits the final vote. The classifier still generates and checks candidates before selection.")
    bars("explanation_compactness", "Explanation size", FIXED + ". Means across five splits.",
         [(label, [sample(frame, d, col)[0] for d in DATA], limit, "", 3)
          for label, frame, col, limit in [("FCA rules per query", prop, "rules", 6),
          ("Conditions per rule", prop, "terms", 15),
          ("Tests per tree path", tree, "mean_tree_path_tests", 9)]],
         "Each panel uses its own unit and scale. The counts describe explanation size, not how easily people understand it.")


if __name__ == "__main__":
    main()
