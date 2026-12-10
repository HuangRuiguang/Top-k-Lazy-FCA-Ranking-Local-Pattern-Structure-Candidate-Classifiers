"""Shared plotting for experiment runs and final reports."""
TITLES = {'raisin': 'Raisin', 'voting': 'Congressional Voting Records',
          'german': 'Statlog (German Credit Data)'}
# Method, legend label, color, marker, marker size, line style, width
STYLES = [
    ('random', 'Random', '#466580', 'o', 6, '--', 1.6),
    ('precision', 'Precision', '#cf6500', 's', 9, '-', 2.6),
    ('lift', 'Lift', '#208354', '^', 5, ':', 2),
    ('hybrid', 'Hybrid', '#bd3158', 'D', 6, '-.', 1.8),
    ('proposed', 'Proposed', '#4329a5', 'o', 9, '-', 2.6),
    ('no_complexity', 'Without complexity penalty', '#96623b', 'v', 5, '--', 1.8),
    ('no_diversity', 'Without diversity penalty', '#007d9a', 'X', 6, ':', 2),
]


def plot_budget(results, name, out, quick=False):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt

    data = results[(results.dataset == name) & (results.pool == 'shared') & (results.k > 0)]
    fig, ax = plt.subplots(figsize=(8, 4.8))
    fig.subplots_adjust(left=.106, right=.97, top=.91, bottom=.31)
    for key, label, color, marker, size, style, width in STYLES:
        scores = data[data.method == key].groupby('k').macro_f1.agg(['mean', 'std'])
        if scores.empty:
            continue
        ax.errorbar(scores.index, scores['mean'], yerr=scores['std'].fillna(0),
                    fmt='none', ecolor=color, alpha=.62, capsize=3, elinewidth=1, zorder=1)
        face = 'none' if key in ('precision', 'proposed') else color
        ax.plot(scores.index, scores['mean'], label=label, color=color, marker=marker,
                ms=size, mfc=face, ls=style, lw=width)
    ax.set_xticks(sorted(data.k.unique()))
    ax.set(xlabel='Candidate budget ($k$)', ylabel='Test Macro-F1')
    ax.set_title(TITLES[name] + (' (SMOKE TEST ONLY)' if quick else ''), fontsize=13)
    ax.grid(axis='y', alpha=.22)
    ax.spines[['top', 'right']].set_visible(False)
    fig.legend(loc='lower center', ncol=4, frameon=False, fontsize=10,
               columnspacing=1.25, handlelength=2.3, bbox_to_anchor=(.5, .008))
    fig.savefig(out / f'{name}_f1_k.png', dpi=250)
    plt.close(fig)
