"""
Generate the organization diagram for LinkedIn post attachment.

Output: assets/claude-company-template-diagram.png
Dimensions: 1200x627 (LinkedIn recommended image size for link posts)
Language: English (matches the public repo README)
"""

from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import numpy as np

OUTPUT = Path(__file__).parent / "claude-company-template-diagram.png"

# ---- Design tokens -----------------------------------------------------

# Claude-inspired palette (warm, professional)
BG = "#FAF7F2"          # warm off-white
INK = "#1F1F1F"         # near-black text
MUTED = "#7A7168"       # subdued text
SECRETARY = "#C15F3C"   # Claude orange
DEPT = "#F5EDE1"        # warm cream for dept boxes
DEPT_BORDER = "#C15F3C"
VAULT = "#5B4A3A"       # deep brown for vault
VAULT_TEXT = "#FAF7F2"
LINE = "#C4B8A8"        # subtle spoke lines
ACCENT = "#3E5B44"      # forest green for annotations

# Font sizes
TITLE_SIZE = 22
SUBTITLE_SIZE = 12
CENTER_LABEL = 14
CENTER_SUB = 9
DEPT_TITLE = 12
DEPT_DESC = 8
VAULT_TITLE = 11
VAULT_DESC = 8
FOOTER_SIZE = 9

# Figure geometry (16:8.36 → 1200x627)
FIG_W_INCH = 12.0
FIG_H_INCH = 6.27
DPI = 100


# ---- Helpers -----------------------------------------------------------

def rounded_box(ax, x, y, w, h, *, facecolor, edgecolor, linewidth=1.2, zorder=2):
    box = FancyBboxPatch(
        (x - w / 2, y - h / 2), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.12",
        facecolor=facecolor, edgecolor=edgecolor, linewidth=linewidth,
        zorder=zorder,
    )
    ax.add_patch(box)


def spoke(ax, x1, y1, x2, y2, color=LINE, lw=1.4, zorder=1):
    ax.plot([x1, x2], [y1, y2], color=color, lw=lw, zorder=zorder,
            solid_capstyle="round")


def label(ax, x, y, text, *, size, weight="normal", color=INK, ha="center", va="center"):
    ax.text(x, y, text, fontsize=size, fontweight=weight, color=color,
            ha=ha, va=va, zorder=5)


# ---- Build the figure --------------------------------------------------

def build():
    fig, ax = plt.subplots(figsize=(FIG_W_INCH, FIG_H_INCH), dpi=DPI)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6.27)
    ax.set_aspect("equal")
    ax.axis("off")

    # ---- Title & subtitle ---------------------------------------------
    label(ax, 6.0, 5.95, "claude-company-template",
          size=TITLE_SIZE, weight="bold", color=INK)
    label(ax, 6.0, 5.60,
          "A virtual organization for Claude Code  ·  6 departments + extensible  ·  Obsidian-vault integrated  ·  MIT",
          size=SUBTITLE_SIZE, color=MUTED)
    # Model tier note on its own line (avoids collision with the title)
    label(ax, 6.0, 5.28,
          "Model tier fixed per role  ·  Opus 4.7 for high-stakes work  ·  Sonnet 4.6 for procedural work",
          size=9, color=MUTED)

    # ---- Center: Secretary --------------------------------------------
    cx, cy = 6.0, 3.05
    r = 0.68
    circ = Circle((cx, cy), r, facecolor=SECRETARY, edgecolor=SECRETARY,
                  linewidth=0, zorder=3)
    ax.add_patch(circ)
    label(ax, cx, cy + 0.14, "Secretary",
          size=CENTER_LABEL, weight="bold", color="white")
    label(ax, cx, cy - 0.18, "entry point  ·  routing",
          size=CENTER_SUB, color="white")

    # ---- 6 departments arranged around the center ---------------------
    # Layout: 3 on left column, 3 on right column
    dept_w, dept_h = 2.7, 0.95

    # Left: technical departments  ·  Right: growth-facing departments
    depts = [
        # (x, y, title, one-liner)
        (2.0, 4.30, "Engineering",       "code · repo · docs · technical content"),
        (10.0, 4.30, "Business",          "sales · marketing · legal · finance"),
        (2.0, 3.05, "Infra-operation",   "MCP · settings · cron · secrets"),
        (10.0, 3.05, "CareerManager",     "long-term strategy · research · pipeline"),
        # bottom-left: internal-facing improvement
        (2.0, 1.80, "EnglishAdvisor",    "coach · reviewer · pattern tracking"),
        # bottom-right: extensibility hint (kept subtle so it doesn't look like a real dept)
        (10.0, 1.80, "+ add your own",   "e.g., research, product, design, ops"),
    ]

    for x, y, title, desc in depts:
        is_extension = title.startswith("+")

        # spoke from Secretary
        dy = y - cy
        dx = x - cx
        dist = (dx * dx + dy * dy) ** 0.5
        sx = cx + r * dx / dist
        sy = cy + r * dy / dist
        edge_x = x - (dept_w / 2) * (1 if dx > 0 else -1)
        edge_y = y

        # dashed spoke for the "+ add your own" hint, solid for real depts
        if is_extension:
            ax.plot([sx, edge_x], [sy, edge_y],
                    linestyle=(0, (3, 3)), color=LINE, lw=1.2, zorder=1)
        else:
            spoke(ax, sx, sy, edge_x, edge_y)

        # dept box (dashed border for the extension hint)
        if is_extension:
            box = FancyBboxPatch(
                (x - dept_w / 2, y - dept_h / 2), dept_w, dept_h,
                boxstyle="round,pad=0.02,rounding_size=0.12",
                facecolor=BG, edgecolor=MUTED, linewidth=1.2,
                linestyle=(0, (4, 3)), zorder=2,
            )
            ax.add_patch(box)
            label(ax, x, y + 0.18, title, size=DEPT_TITLE, weight="bold", color=MUTED)
            label(ax, x, y - 0.20, desc, size=DEPT_DESC, color=MUTED)
        else:
            rounded_box(ax, x, y, dept_w, dept_h,
                        facecolor=DEPT, edgecolor=DEPT_BORDER, linewidth=1.4)
            label(ax, x, y + 0.18, title, size=DEPT_TITLE, weight="bold", color=INK)
            label(ax, x, y - 0.20, desc, size=DEPT_DESC, color=MUTED)

    # ---- Bottom band: Obsidian Vault ----------------------------------
    vault_w = 10.4
    vault_h = 0.72
    vault_cx = 6.0
    vault_cy = 0.65
    rounded_box(ax, vault_cx, vault_cy, vault_w, vault_h,
                facecolor=VAULT, edgecolor=VAULT, linewidth=0)
    label(ax, vault_cx, vault_cy + 0.13,
          "Obsidian Context Vault",
          size=VAULT_TITLE, weight="bold", color=VAULT_TEXT)
    label(ax, vault_cx, vault_cy - 0.17,
          "04_Context/  ·  00_Inbox/  ·  01_Project/  ·  AI Handoff.md   —   read on arrival, written back after work",
          size=VAULT_DESC, color=VAULT_TEXT)

    # Dashed connectors from each dept to the vault to show read/write
    for x, y, _, _ in depts:
        ax.plot([x, x], [y - dept_h / 2 - 0.05, vault_cy + vault_h / 2],
                linestyle=(0, (2, 3)), color=LINE, lw=0.9, zorder=1)
    # And from Secretary to vault
    ax.plot([cx, cx], [cy - r - 0.05, vault_cy + vault_h / 2],
            linestyle=(0, (2, 3)), color=LINE, lw=0.9, zorder=1)

    # ---- Footer -------------------------------------------------------
    label(ax, 6.0, 0.12,
          "github.com/Sh002525/claude-company-template",
          size=FOOTER_SIZE, weight="bold", color=SECRETARY)

    plt.tight_layout(pad=0.4)
    return fig


def main():
    fig = build()
    fig.savefig(OUTPUT, dpi=DPI, facecolor=BG, bbox_inches="tight",
                pad_inches=0.15)
    print(f"Saved: {OUTPUT}")
    print(f"Size: {FIG_W_INCH * DPI:.0f}x{FIG_H_INCH * DPI:.0f} px")


if __name__ == "__main__":
    main()
