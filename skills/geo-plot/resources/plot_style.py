"""Reusable publication-grade matplotlib style helper for the geo-plot skill."""

from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt

LABEL_FONT = {
    "fontfamily": "Times New Roman",
    "fontweight": "bold",
    "fontsize": 11,
}

PANEL_FONT = {
    "fontfamily": "Times New Roman",
    "fontweight": "bold",
    "fontsize": 11.5,
}

PRIMARY_COLORS = ("k", "tab:red", "tab:blue")
MULTI_COLORS = ("#1f77b4", "#2ca02c", "#9467bd", "#ff7f0e", "#d62728")

FIGSIZE_PRESETS = {
    "single": (8.0, 4.1),
    "1x2": (9.2, 3.7),
    "1x3": (10.6, 3.45),
    "2x2": (8.8, 6.2),
}


def apply_journal_style(dpi: int = 100) -> None:
    """Configure global matplotlib rcParams for Tectonophysics / JGR / GJI aesthetics."""
    plt.rcParams.update(
        {
            "figure.dpi": dpi,
            "font.family": "Arial",
            "font.size": 10.5,
            "xtick.labelsize": 9.5,
            "ytick.labelsize": 9.5,
            "legend.fontsize": 8.5,
            "mathtext.fontset": "stix",
            "axes.unicode_minus": False,
            "axes.spines.top": True,
            "axes.spines.right": True,
            "axes.linewidth": 0.9,
        }
    )


def style_ax(ax: plt.Axes, panel_label: str | None = None) -> None:
    """Apply closed-box subtle grid, outward ticks, and optional top-left panel tag.

    Note: Omit ``panel_label`` (or pass a descriptive title without ``(a)``)
    for single-panel figures.
    """
    ax.grid(True, which="both", alpha=0.25, lw=0.6)
    ax.tick_params(direction="out", which="both", length=3.5, width=0.8)
    if panel_label is not None:
        ax.text(
            0.01,
            1.02,
            panel_label,
            transform=ax.transAxes,
            fontdict=PANEL_FONT,
            va="bottom",
            ha="left",
        )


def save_pub_fig(fig: plt.Figure, out_path: str | Path, dpi: int = 300) -> Path:
    """Save a publication-ready figure with tight bounding box."""
    dest = Path(out_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(dest, dpi=dpi, bbox_inches="tight")
    return dest
