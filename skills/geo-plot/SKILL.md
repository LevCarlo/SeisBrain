---
name: geo-plot
description: >-
  Publication-grade scientific and geophysical plotting conventions tailored to the
  user's journal aesthetic (Tectonophysics / JGR / GJI style). Use whenever creating,
  polishing, or reviewing matplotlib figures in Python scripts or Jupyter notebooks,
  exporting manuscript/Supporting Information figures, or when the user invokes /geo-plot.
---

# Geo-Plot: Publication-Grade Scientific Plotting Style

Apply these conventions whenever generating or updating matplotlib figures for analysis notebooks, manuscripts, or Supporting Information.

For a drop-in Python style helper (`apply_journal_style`, `style_ax`, `save_pub_fig`, color palettes, and font dicts), import or copy from [plot_style.py](./resources/plot_style.py).

## 1. Typography (Mixed Journal Standard)

- **Global ticks & legends**: `Arial` (`xtick/ytick`: `9.5 pt`, `legend`: `8.0–8.5 pt`).
- **Axis labels (`xlabel`, `ylabel`)**: `Times New Roman`, **bold**, `11 pt`.
- **Panel tags (`(a)`, `(b)`, `(c)`) & panel headers**: `Times New Roman`, **bold**, `11.5 pt`, placed outside the top-left corner of each axes box:
  ```python
  ax.text(0.01, 1.02, "(a)", transform=ax.transAxes, fontdict=PANEL_FONT, va="bottom", ha="left")
  ```
- **Math & exponents**: `mathtext.fontset = "stix"` and `axes.unicode_minus = False`.
  - **Never** use raw Unicode superscripts (such as `⁻¹` or `⁻⁴`) inside Arial strings, as missing glyphs render as tofu boxes (`□`). Always use mathtext: `r"$\mathrm{m\,s^{-1}\,V^{-1}}$"`.

## 2. Frame, Grid & Panel Rules

- **Closed 4-sided box**: Keep all four spines (`top=True, right=True`, `axes.linewidth=0.9`).
- **Subtle grid & ticks**: Major + minor grid `ax.grid(True, which="both", alpha=0.25, lw=0.6)`; outward ticks `ax.tick_params(direction="out", which="both", length=3.5, width=0.8)`.
- **Single-panel rule**: **Do NOT add `(a)` to a single-panel figure.** Only multi-panel figures use `(a)`, `(b)`, `(c)`.
- **No cluttered suptitles**: Omit `fig.suptitle()` on publication figures; put figure titles and explanations in the Figure Caption.

## 3. SI Unit Conventions (Elsevier / AGU Standard)

- **Always use parentheses `(...)`** for axis units: `Frequency (Hz)`, `Phase (deg)`, `Distance (km)`.
- **Never** use square brackets `[Hz]` and **never** mix `()` and `[]` across panels or figures.
- Avoid nested parentheses by writing SI negative exponents in STIX mathtext:
  - `r"Acceleration PSD (dB rel. $\mathrm{m^2\,s^{-4}\,Hz^{-1}}$)"`
  - `r"Inverse Gain $|H^{-1}\cdot W|$ ($\mathrm{m\,s^{-1}\,V^{-1}}$)"`

## 4. Color Palette

- **2–3 primary curves**: High-contrast minimalist palette — black (`"k"`), `"tab:red"`, `"tab:blue"`.
- **Reference lines & bands**: `"tab:gray"` dashed/dotted lines (`lw=0.8–1.0`) and light shading (`alpha=0.10–0.14`).
- **Multi-station overlay (4–6 curves)**: `["#1f77b4", "#2ca02c", "#9467bd", "#ff7f0e", "#d62728"]`.
- Keep legends compact with light opaque frame (`frameon=True, framealpha=0.92–0.94`).

## 5. Screen-Friendly Sizing & 300 dpi Export

- Set notebook display `figure.dpi = 100` so every figure fits cleanly inside a standard laptop screen without scrolling.
- Recommended `figsize` (inches):
  - **Single panel**: `(7.8–8.2, 4.0–4.2)`
  - **1×2 horizontal**: `(8.8–9.8, 3.6–3.9)`
  - **1×3 horizontal (double-column strip)**: `(10.4–10.8, 3.4–3.6)`
  - **2×2 grid**: `(8.8, 6.2)`
- Prefer horizontal multi-panel layouts (`1×2`, `1×3`) over tall vertical stacks when panels are readable side-by-side.
- Save publication copies at **`dpi=300, bbox_inches="tight"`** (e.g., under `figures/`).

## 6. Mandatory Figure Caption (Notebooks & Reports)

Place a structured Markdown caption immediately below every figure:
1. **Purpose (作图目的)**: What scientific or QA question the figure answers.
2. **Visual Guide (各子图/曲线/参考线含义)**: Concise explanation of each panel, curve, and threshold line.
3. **Key Conclusion (核心结论)**: The concrete quantitative takeaway or parameter decision supported by the figure.

## 7. Visual QA Checklist (Required Before Finishing)

After generating or updating any figure, inspect the rendered PNG with `read_file` and verify:
1. Zero missing-glyph tofu boxes (`□`) in labels, units, or legends.
2. Zero overlapping text, clipped tick labels, or legends obscuring key curve features.
3. Units consistently use `(...)`, single-panel figures have no `(a)`, and all 4 box spines are intact.
4. Entire figure is readable at a glance on a standard laptop screen.
