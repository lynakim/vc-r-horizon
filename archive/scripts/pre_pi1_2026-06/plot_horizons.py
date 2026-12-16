#!/usr/bin/env python3
"""
Plot the task-completion time horizon for robotic manipulation systems.
Analogous to METR's time horizon plots for LLM agents.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import LogLocator, LogFormatter
from datetime import datetime
import os

# Paths
DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'manipulation_horizons.csv')
FIGURES_DIR = os.path.join(os.path.dirname(__file__), '..', 'figures')
os.makedirs(FIGURES_DIR, exist_ok=True)

# Style
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.size': 11,
    'axes.titlesize': 14,
    'axes.labelsize': 12,
    'figure.facecolor': 'white',
    'axes.facecolor': 'white',
    'axes.grid': True,
    'grid.alpha': 0.3,
    'grid.linestyle': '--',
})

CATEGORY_COLORS = {
    'tabletop': '#2196F3',
    'mobile_manipulation': '#FF9800',
}
CATEGORY_LABELS = {
    'tabletop': 'Tabletop / Fixed-base',
    'mobile_manipulation': 'Mobile Manipulation',
}
QUALITY_MARKERS = {
    'benchmark': 'o',
    'paper_demo': 's',
    'public_demo': '^',
}

# Notable non-frontier systems to label on the main plot.
# Maps system_name → (x_offset, y_offset) for annotation placement.
NOTABLE_SYSTEMS = {
    'RT-1': (10, -14),
    'RT-2': (10, 10),
    'SayCan': (-60, 12),
    'Mobile ALOHA': (10, -14),
    'FurnitureBench': (-85, -14),
    'Diffusion Policy': (-95, 8),
    'QT-Opt': (8, -14),
    'HIL-SERL': (10, -14),
    'Figure 02 at BMW': (-110, -14),
}

# METR Horizon v1.1 per-model 50% horizons (point estimates, in minutes).
# Source: https://metr.org/assets/benchmark_results_1_1.yaml
METR_V1_1_POINTS = [
    ('GPT-2',                  datetime(2019, 2, 14),  0.054),
    ('davinci-002',            datetime(2020, 5, 28),  0.144),
    ('GPT-3.5 Turbo Instruct', datetime(2022, 3, 15),  0.599),
    ('GPT-4',                  datetime(2023, 3, 14),  3.987),
    ('GPT-4 1106',             datetime(2023, 11, 6),  4.045),
    ('Claude 3 Opus',          datetime(2024, 3, 4),   3.952),
    ('GPT-4 Turbo',            datetime(2024, 4, 9),   3.733),
    ('GPT-4o',                 datetime(2024, 5, 13),  6.991),
    ('Claude 3.5 Sonnet (Jun)', datetime(2024, 6, 20), 11.395),
    ('o1-preview',             datetime(2024, 9, 12),  20.327),
    ('Claude 3.5 Sonnet (Oct)', datetime(2024, 10, 22), 20.523),
    ('o1',                     datetime(2024, 12, 5),  38.832),
    ('Claude 3.7 Sonnet',      datetime(2025, 2, 24),  60.389),
    ('o3',                     datetime(2025, 4, 16),  119.733),
    ('Claude 4 Opus',          datetime(2025, 5, 22),  100.366),
    ('Claude 4.1 Opus',        datetime(2025, 8, 5),   100.472),
    ('GPT-5',                  datetime(2025, 8, 7),   203.013),
    ('Gemini 3 Pro',           datetime(2025, 11, 18), 224.326),
    ('GPT-5.1 Codex Max',      datetime(2025, 11, 19), 223.715),
    ('Claude Opus 4.5',        datetime(2025, 11, 24), 292.995),
    ('GPT-5.2',                datetime(2025, 12, 11), 352.249),
    ('GPT-5.3 Codex',          datetime(2026, 2, 5),   349.531),
    ('Claude Opus 4.6',        datetime(2026, 2, 5),   718.807),
    ('Gemini 3.1 Pro',         datetime(2026, 2, 19),  384.147),
    ('GPT-5.4',                datetime(2026, 3, 5),   341.735),
    ('Claude Mythos (preview)', datetime(2026, 4, 7),  1044.780),
]
# Doubling times reported by METR in the same release.
METR_DOUBLING_DAYS_ALL = 187.78    # ~6.2 mo, 2019–2026 stitched fit
METR_DOUBLING_DAYS_2023 = 128.74   # ~4.2 mo, from-2023-on fit


def load_data():
    df = pd.read_csv(DATA_PATH)
    df['date'] = pd.to_datetime(df['date'])
    df['human_time_minutes'] = df['human_time_seconds'] / 60.0
    df['human_time_hours'] = df['human_time_seconds'] / 3600.0
    return df


def compute_frontier(df, success_threshold=50, real_only=True):
    """Compute the frontier envelope.

    Canonical frontier is real-world only (sim results are tracked but
    don't anchor the envelope). Pass real_only=False for sensitivity.
    """
    filtered = df[df['success_rate'] >= success_threshold].copy()
    if real_only:
        filtered = filtered[filtered['sim_or_real'] == 'real']
    # Criterion 3 (N >= 10): keep in sync with rebuild_dataset.compute_is_frontier
    filtered = filtered[filtered['num_trials'] >= 10]
    filtered = filtered.sort_values('date')

    frontier_points = []
    max_time = 0
    for _, row in filtered.iterrows():
        if row['human_time_seconds'] >= max_time:
            max_time = row['human_time_seconds']
            frontier_points.append(row)

    return pd.DataFrame(frontier_points)


def format_duration(seconds):
    """Format seconds into human-readable duration."""
    if seconds < 60:
        return f"{seconds:.0f}s"
    elif seconds < 3600:
        return f"{seconds/60:.0f}min"
    else:
        return f"{seconds/3600:.1f}hr"


def plot_main(df, frontier_df, save=True):
    """Main METR-style plot: all data points + frontier line.

    All dataset rows are real-world (sim-only rows were removed in the
    May 2026 audit); points are category-colored circles, ≥50% filled,
    <50% hollow.
    """
    fig, ax = plt.subplots(figsize=(14, 8))

    real_df = df[df['sim_or_real'] == 'real']

    # Real systems by category, ≥50% filled, <50% hollow
    for cat, color in CATEGORY_COLORS.items():
        cat_data = real_df[real_df['category'] == cat]
        if len(cat_data) == 0:
            continue

        reliable = cat_data[cat_data['success_rate'] >= 50]
        if len(reliable) > 0:
            ax.scatter(reliable['date'], reliable['human_time_seconds'],
                      c=color, marker='o', s=80, alpha=0.75,
                      label=f"{CATEGORY_LABELS[cat]} (real, ≥50%)",
                      edgecolors='white', linewidth=0.5, zorder=3)

        unreliable = cat_data[cat_data['success_rate'] < 50]
        if len(unreliable) > 0:
            ax.scatter(unreliable['date'], unreliable['human_time_seconds'],
                      facecolors='none', edgecolors=color, marker='o', s=80,
                      alpha=0.5, linewidth=1.5, zorder=2,
                      label=f"{CATEGORY_LABELS[cat]} (real, <50%)")

    # Plot frontier line (real-world ≥50% only)
    if len(frontier_df) > 0:
        ax.plot(frontier_df['date'], frontier_df['human_time_seconds'],
                color='#E91E63', linewidth=2.5, alpha=0.85, zorder=4,
                label='Frontier (real-world, ≥50%)')
        ax.scatter(frontier_df['date'], frontier_df['human_time_seconds'],
                  color='#E91E63', s=120, zorder=5, edgecolors='white',
                  linewidth=1.5)

    # Label frontier points
    frontier_names = set(frontier_df['system_name'].values) if len(frontier_df) > 0 else set()
    for _, row in frontier_df.iterrows():
        label = row['system_name']
        offset = (10, 10)
        ax.annotate(label, (row['date'], row['human_time_seconds']),
                   textcoords="offset points", xytext=offset,
                   fontsize=8, fontweight='bold', color='#333',
                   arrowprops=dict(arrowstyle='->', color='#999', lw=0.8))

    # Label notable non-frontier systems
    for _, row in df.iterrows():
        name = row['system_name']
        # Check if this system (or a prefix of it) matches a notable entry
        matched_key = None
        for key in NOTABLE_SYSTEMS:
            if key in name:
                matched_key = key
                break
        if matched_key is None:
            continue
        if name in frontier_names:
            continue  # already labeled as frontier
        offset = NOTABLE_SYSTEMS[matched_key]
        ax.annotate(matched_key, (row['date'], row['human_time_seconds']),
                   textcoords="offset points", xytext=offset,
                   fontsize=7, fontstyle='italic', color='#666',
                   arrowprops=dict(arrowstyle='->', color='#bbb', lw=0.6))

    # Y-axis: log scale with human-readable labels
    ax.set_yscale('log')
    y_ticks = [5, 10, 30, 60, 300, 600, 1800, 3600, 7200]
    y_labels = ['5s', '10s', '30s', '1min', '5min', '10min', '30min', '1hr', '2hr']
    ax.set_yticks(y_ticks)
    ax.set_yticklabels(y_labels)
    ax.set_ylim(3, 10000)

    # X-axis
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    ax.set_xlim(datetime(2015, 6, 1), datetime(2026, 1, 1))

    ax.set_xlabel('Date')
    ax.set_ylabel('Human-Equivalent Task Duration')
    ax.set_title('Robotic Manipulation Task Horizon Over Time\n'
                 '(Longest task completed at ≥50% success rate, measured in human-equivalent time)',
                 fontsize=13)

    # Legend
    handles, labels = ax.get_legend_handles_labels()
    # Deduplicate
    by_label = dict(zip(labels, handles))
    ax.legend(by_label.values(), by_label.keys(),
              loc='upper left', fontsize=9, framealpha=0.9)

    plt.tight_layout()
    if save:
        fig.savefig(os.path.join(FIGURES_DIR, 'main_horizon_plot.png'), dpi=200, bbox_inches='tight')
        fig.savefig(os.path.join(FIGURES_DIR, 'main_horizon_plot.svg'), bbox_inches='tight')
        print(f"Saved main plot to {FIGURES_DIR}/main_horizon_plot.png")
    return fig, ax


def plot_by_category(df, save=True):
    """Separate plots for tabletop vs mobile manipulation."""
    fig, axes = plt.subplots(1, 2, figsize=(16, 7), sharey=True)

    for idx, (cat, color) in enumerate(CATEGORY_COLORS.items()):
        ax = axes[idx]
        mask = df['category'] == cat
        cat_data = df[mask]

        # Filter for >=50% success
        reliable = cat_data[cat_data['success_rate'] >= 50]

        if len(cat_data) > 0:
            ax.scatter(cat_data['date'], cat_data['human_time_seconds'],
                      c=color, s=60, alpha=0.5, edgecolors='white', linewidth=0.5)

        # Frontier for this category
        frontier = compute_frontier(cat_data, success_threshold=50)
        if len(frontier) > 0:
            ax.plot(frontier['date'], frontier['human_time_seconds'],
                    color=color, linewidth=2.5, alpha=0.9)
            for _, row in frontier.iterrows():
                ax.annotate(row['system_name'],
                           (row['date'], row['human_time_seconds']),
                           textcoords="offset points", xytext=(8, 8),
                           fontsize=7, fontweight='bold')

        ax.set_yscale('log')
        y_ticks = [5, 10, 30, 60, 300, 600, 1800, 3600]
        y_labels = ['5s', '10s', '30s', '1min', '5min', '10min', '30min', '1hr']
        ax.set_yticks(y_ticks)
        ax.set_yticklabels(y_labels)
        ax.set_ylim(3, 10000)
        ax.xaxis.set_major_locator(mdates.YearLocator())
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
        ax.set_xlim(datetime(2015, 6, 1), datetime(2026, 1, 1))
        ax.set_title(CATEGORY_LABELS[cat], fontsize=13, color=color)
        ax.set_xlabel('Date')
        ax.grid(True, alpha=0.3, linestyle='--')

    axes[0].set_ylabel('Human-Equivalent Task Duration')
    fig.suptitle('Task Horizon by Category', fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()

    if save:
        fig.savefig(os.path.join(FIGURES_DIR, 'category_comparison.png'), dpi=200, bbox_inches='tight')
        print(f"Saved category plot to {FIGURES_DIR}/category_comparison.png")
    return fig, axes


def plot_with_metr_overlay(df, frontier_df, save=True):
    """Overlay approximate METR LLM agent horizon for comparison."""
    fig, ax = plt.subplots(figsize=(14, 8))

    # METR LLM agent trend line, fit directly to METR's Horizon v1.1
    # per-model points (benchmark_results_1_1.yaml). Slope is METR's
    # published all-time doubling time; intercept is least-squares on
    # those same points.
    metr_dates = np.array([p[1] for p in METR_V1_1_POINTS])
    metr_seconds = np.array([p[2] * 60.0 for p in METR_V1_1_POINTS])
    ref_date = datetime(2025, 1, 1)
    days_from_ref = np.array([(d - ref_date).days for d in metr_dates])

    slope_all = np.log(2) / METR_DOUBLING_DAYS_ALL
    intercept_all = np.mean(np.log(metr_seconds) - slope_all * days_from_ref)
    line_dates_all = [datetime(2018, 6, 1), datetime(2026, 6, 1)]
    line_days_all = np.array([(d - ref_date).days for d in line_dates_all])
    ax.plot(line_dates_all, np.exp(intercept_all + slope_all * line_days_all),
            color='#9C27B0', linewidth=2, alpha=0.7, linestyle='--',
            label='METR LLM agents (50% horizon, ~6.2-mo doubling)',
            zorder=2)

    # Crossover marker: METR's measured GPT-3.5-Instruct horizon (36s, Mar
    # 2022) was at rough parity with the robot frontier (Form2Fit, 30s);
    # by GPT-4 (Mar 2023) LLM agents were decisively ahead.
    # See scripts/supplementary_cuts.py §3.
    crossover_date = datetime(2022, 6, 1)
    ax.axvline(crossover_date, color='#9C27B0', linewidth=1, alpha=0.35,
               linestyle=':')
    ax.text(crossover_date, 25000, ' LLM agents overtake\n robots (~2022)',
            fontsize=8, color='#9C27B0', alpha=0.9, va='top')

    # Plot robot frontier
    if len(frontier_df) > 0:
        ax.plot(frontier_df['date'], frontier_df['human_time_seconds'],
                color='#E91E63', linewidth=2.5, alpha=0.9, zorder=4,
                label='Robot Manipulation Frontier')
        ax.scatter(frontier_df['date'], frontier_df['human_time_seconds'],
                  color='#E91E63', s=100, zorder=5, edgecolors='white', linewidth=1.5)

        for _, row in frontier_df.iterrows():
            ax.annotate(row['system_name'],
                       (row['date'], row['human_time_seconds']),
                       textcoords="offset points", xytext=(10, 10),
                       fontsize=8, fontweight='bold', color='#333',
                       arrowprops=dict(arrowstyle='->', color='#999', lw=0.8))

    # All robot data points (all rows are real-world)
    frontier_names = set(frontier_df['system_name'].values) if len(frontier_df) > 0 else set()
    real_df = df[df['sim_or_real'] == 'real']
    for cat, color in CATEGORY_COLORS.items():
        cat_data = real_df[real_df['category'] == cat]
        reliable = cat_data[cat_data['success_rate'] >= 50]
        if len(reliable) > 0:
            ax.scatter(reliable['date'], reliable['human_time_seconds'],
                      c=color, marker='o', s=50, alpha=0.5, edgecolors='white', linewidth=0.5,
                      label=f"{CATEGORY_LABELS[cat]} (real)", zorder=3)
        unreliable = cat_data[cat_data['success_rate'] < 50]
        if len(unreliable) > 0:
            ax.scatter(unreliable['date'], unreliable['human_time_seconds'],
                      facecolors='none', edgecolors=color, marker='o', s=50, alpha=0.35,
                      linewidth=1.2, zorder=2,
                      label=f"{CATEGORY_LABELS[cat]} (real, <50%)")

    # Label notable non-frontier systems on comparison plot too
    for _, row in df.iterrows():
        name = row['system_name']
        matched_key = None
        for key in NOTABLE_SYSTEMS:
            if key in name:
                matched_key = key
                break
        if matched_key is None or name in frontier_names:
            continue
        offset = NOTABLE_SYSTEMS[matched_key]
        ax.annotate(matched_key, (row['date'], row['human_time_seconds']),
                   textcoords="offset points", xytext=offset,
                   fontsize=7, fontstyle='italic', color='#666',
                   arrowprops=dict(arrowstyle='->', color='#bbb', lw=0.6))

    ax.set_yscale('log')
    y_ticks = [5, 10, 30, 60, 300, 600, 1800, 3600, 7200, 21600, 43200]
    y_labels = ['5s', '10s', '30s', '1min', '5min', '10min', '30min', '1hr', '2hr', '6hr', '12hr']
    ax.set_yticks(y_ticks)
    ax.set_yticklabels(y_labels)
    ax.set_ylim(3, 80000)

    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    ax.set_xlim(datetime(2015, 6, 1), datetime(2026, 7, 1))

    ax.set_xlabel('Date')
    ax.set_ylabel('Human-Equivalent Task Duration (log scale)')
    ax.set_title('Robot Manipulation vs. LLM Agent Task Horizons\n'
                 '(50% reliability threshold, human-equivalent time)',
                 fontsize=13)

    ax.legend(loc='upper left', fontsize=9, framealpha=0.9)
    plt.tight_layout()

    if save:
        fig.savefig(os.path.join(FIGURES_DIR, 'robot_vs_llm_comparison.png'), dpi=200, bbox_inches='tight')
        print(f"Saved comparison plot to {FIGURES_DIR}/robot_vs_llm_comparison.png")
    return fig, ax


THRESHOLD_COLORS = {
    50: '#E91E63', 70: '#FF9800', 80: '#4CAF50', 90: '#2196F3', 95: '#9C27B0',
}


def plot_sensitivity(df, thresholds=(50, 70, 80, 90, 95), save=True,
                     filename='sensitivity_thresholds.png'):
    """Show how the frontier changes at different success thresholds.

    Small-multiples view: one panel per threshold (frontier line over the
    faint scatter of eligible rows), plus a final panel overlaying all
    thresholds for comparison.
    """
    n_panels = len(thresholds) + 1
    n_cols = 3 if n_panels > 4 else 2
    n_rows = int(np.ceil(n_panels / n_cols))
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(7 * n_cols, 5 * n_rows),
                             sharey=True)
    axes = np.atleast_1d(axes).flatten()

    real_df = df[df['sim_or_real'] == 'real']

    def style_axis(ax):
        ax.set_yscale('log')
        y_ticks = [5, 10, 30, 60, 300, 600, 1800, 3600]
        y_labels = ['5s', '10s', '30s', '1min', '5min', '10min', '30min', '1hr']
        ax.set_yticks(y_ticks)
        ax.set_yticklabels(y_labels)
        ax.set_ylim(3, 10000)
        ax.xaxis.set_major_locator(mdates.YearLocator(2))
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
        ax.set_xlim(datetime(2015, 6, 1), datetime(2026, 1, 1))
        ax.grid(True, alpha=0.3, linestyle='--')

    # One panel per threshold
    for i, thresh in enumerate(thresholds):
        ax = axes[i]
        color = THRESHOLD_COLORS.get(thresh, '#666')
        eligible = real_df[real_df['success_rate'] >= thresh]
        if len(eligible) > 0:
            ax.scatter(eligible['date'], eligible['human_time_seconds'],
                       c='#999', s=30, alpha=0.4, zorder=1)
        frontier = compute_frontier(df, success_threshold=thresh)
        if len(frontier) > 0:
            ax.plot(frontier['date'], frontier['human_time_seconds'],
                    color=color, linewidth=2.5, alpha=0.9, zorder=3,
                    marker='o', markersize=6)
            last = frontier.iloc[-1]
            ax.annotate(last['system_name'],
                        (last['date'], last['human_time_seconds']),
                        textcoords='offset points', xytext=(-10, 10),
                        ha='right', fontsize=8, fontweight='bold', color=color)
        style_axis(ax)
        ax.set_title(f'≥{thresh}% success  (N={len(frontier)})',
                     fontsize=12, color=color, fontweight='bold')

    # Final panel: all thresholds overlaid
    ax = axes[len(thresholds)]
    for thresh in thresholds:
        color = THRESHOLD_COLORS.get(thresh, '#666')
        frontier = compute_frontier(df, success_threshold=thresh)
        if len(frontier) > 0:
            ax.plot(frontier['date'], frontier['human_time_seconds'],
                    color=color, linewidth=2, alpha=0.85,
                    label=f'≥{thresh}% (N={len(frontier)})',
                    marker='o', markersize=4)
    style_axis(ax)
    ax.set_title('All thresholds overlaid', fontsize=12, fontweight='bold')
    ax.legend(loc='upper left', fontsize=9, framealpha=0.9)

    # Hide any unused panels
    for ax in axes[n_panels:]:
        ax.set_visible(False)

    for ax in axes[:n_panels]:
        ax.set_xlabel('Date')
    for i in range(0, n_panels, n_cols):
        axes[i].set_ylabel('Human-Equivalent Task Duration')

    fig.suptitle('Frontier Sensitivity to Success Rate Threshold',
                 fontsize=14, fontweight='bold', y=1.00)
    plt.tight_layout()

    if save:
        fig.savefig(os.path.join(FIGURES_DIR, filename), dpi=200, bbox_inches='tight')
        print(f"Saved sensitivity plot to {FIGURES_DIR}/{filename}")
    return fig, axes


def _fit_doubling(frontier_df):
    """Log-linear fit on frontier points → (doubling_months, r_squared)."""
    t = (frontier_df['date'] - pd.Timestamp('2015-06-01')).dt.days / 365.25
    log_y = np.log(frontier_df['human_time_seconds'].values.astype(float))
    slope, intercept = np.polyfit(t, log_y, 1)
    pred = intercept + slope * t
    ss_res = ((log_y - pred) ** 2).sum()
    ss_tot = ((log_y - log_y.mean()) ** 2).sum()
    r2 = 1 - ss_res / ss_tot if ss_tot > 0 else float('nan')
    doubling_months = np.log(2) / slope * 12 if slope > 0 else float('inf')
    return doubling_months, r2


def plot_binary_vs_mixed_frontier(df, save=True):
    """Plot the canonical (binary + rubric) frontier and the binary-only
    frontier on the same axes. They are identical through Oct 2024 and
    diverge only at the recent end, where rubric-scored generalist VLAs
    (π0, π0.5) extend the mixed frontier above the binary line.
    """
    fig, ax = plt.subplots(figsize=(14, 8))

    # Background scatter: all real-world rows
    real_df = df[df['sim_or_real'] == 'real']
    binary_pts = real_df[real_df['success_type'] == 'binary']
    rubric_pts = real_df[real_df['success_type'] == 'rubric_progress']

    if len(binary_pts) > 0:
        ax.scatter(binary_pts['date'], binary_pts['human_time_seconds'],
                   c='#bbb', s=35, alpha=0.45, marker='o', zorder=1,
                   label='All real-world (binary)')
    if len(rubric_pts) > 0:
        ax.scatter(rubric_pts['date'], rubric_pts['human_time_seconds'],
                   facecolors='none', edgecolors='#bbb', s=50, alpha=0.5,
                   marker='D', linewidth=1, zorder=1,
                   label='All real-world (rubric)')

    # Mixed frontier (canonical: binary + rubric, ≥50%)
    mixed = compute_frontier(df, success_threshold=50, real_only=True)
    if len(mixed) > 0:
        ax.plot(mixed['date'], mixed['human_time_seconds'],
                color='#E91E63', linewidth=2.5, alpha=0.9, zorder=4,
                label=f'Mixed frontier — binary + rubric (N={len(mixed)})',
                marker='o', markersize=8)

    # Binary-only frontier
    df_binary = df[df['success_type'] == 'binary']
    binary_frontier = compute_frontier(df_binary, success_threshold=50, real_only=True)
    if len(binary_frontier) > 0:
        ax.plot(binary_frontier['date'], binary_frontier['human_time_seconds'],
                color='#2196F3', linewidth=2.5, alpha=0.9, zorder=5,
                label=f'Binary-only frontier (N={len(binary_frontier)})',
                marker='s', markersize=7, linestyle='--')

    # Annotate key divergence points
    for _, r in mixed.iterrows():
        if r['success_type'] == 'rubric_progress':
            ax.annotate(f"{r['system_name']}\n(rubric)",
                        (r['date'], r['human_time_seconds']),
                        textcoords='offset points', xytext=(10, 10),
                        fontsize=8, fontweight='bold', color='#E91E63',
                        arrowprops=dict(arrowstyle='->', color='#E91E63', lw=0.7))

    # Annotate the tail of the binary frontier
    if len(binary_frontier) > 0:
        last_binary = binary_frontier.iloc[-1]
        ax.annotate(f"{last_binary['system_name']}\n(binary)",
                    (last_binary['date'], last_binary['human_time_seconds']),
                    textcoords='offset points', xytext=(-110, -25),
                    fontsize=8, fontweight='bold', color='#2196F3',
                    arrowprops=dict(arrowstyle='->', color='#2196F3', lw=0.7))

    # Y-axis: log
    ax.set_yscale('log')
    y_ticks = [5, 10, 30, 60, 300, 600, 1800, 3600]
    y_labels = ['5s', '10s', '30s', '1min', '5min', '10min', '30min', '1hr']
    ax.set_yticks(y_ticks)
    ax.set_yticklabels(y_labels)
    ax.set_ylim(3, 10000)

    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    ax.set_xlim(datetime(2015, 6, 1), datetime(2026, 1, 1))

    mixed_dbl, mixed_r2 = _fit_doubling(mixed)
    binary_dbl, binary_r2 = _fit_doubling(binary_frontier)
    ax.set_xlabel('Date')
    ax.set_ylabel('Human-Equivalent Task Duration')
    ax.set_title('Binary vs. mixed frontier — diverge only in 2024–2025\n'
                 f'Mixed (binary + rubric): {mixed_dbl:.1f}mo doubling, '
                 f'R² = {mixed_r2:.2f}, N = {len(mixed)}\n'
                 f'Binary-only: {binary_dbl:.1f}mo doubling, '
                 f'R² = {binary_r2:.2f}, N = {len(binary_frontier)}',
                 fontsize=12)
    ax.legend(loc='upper left', fontsize=9, framealpha=0.9)
    ax.grid(True, alpha=0.3, linestyle='--')

    plt.tight_layout()
    if save:
        fig.savefig(os.path.join(FIGURES_DIR, 'binary_vs_mixed_frontier.png'),
                    dpi=200, bbox_inches='tight')
        print(f"Saved binary-vs-mixed plot to {FIGURES_DIR}/binary_vs_mixed_frontier.png")
    return fig, ax


def main():
    print("Loading data...")
    df = load_data()
    print(f"Loaded {len(df)} data points")

    if len(df) == 0:
        print("No data points found. Please populate data/manipulation_horizons.csv first.")
        return

    # Summary stats
    print(f"\nCategories: {df['category'].value_counts().to_dict()}")
    print(f"Sim vs Real: {df['sim_or_real'].value_counts().to_dict()}")
    print(f"Date range: {df['date'].min()} to {df['date'].max()}")
    print(f"Human time range: {format_duration(df['human_time_seconds'].min())} to {format_duration(df['human_time_seconds'].max())}")

    # Compute frontier
    frontier_df = compute_frontier(df, success_threshold=50)
    print(f"\nFrontier points (≥50% success): {len(frontier_df)}")
    if len(frontier_df) > 0:
        print("\nFrontier systems:")
        for _, row in frontier_df.iterrows():
            print(f"  {row['date'].strftime('%Y-%m')} | {row['system_name']:25s} | "
                  f"{format_duration(row['human_time_seconds']):>6s} | "
                  f"{row['success_rate']:.0f}% success | {row['task_description'][:60]}")

    # Generate all plots
    print("\nGenerating plots...")
    plot_main(df, frontier_df)
    plot_by_category(df)
    plot_with_metr_overlay(df, frontier_df)
    # 50/70/80 panels per review decision (≥90/95 fits quoted in blog text);
    # pass thresholds=(50, 70, 80, 90, 95) for the full small-multiples view.
    plot_sensitivity(df, thresholds=(50, 70, 80))
    plot_binary_vs_mixed_frontier(df)
    print("\nDone! Check the figures/ directory.")


if __name__ == '__main__':
    main()
