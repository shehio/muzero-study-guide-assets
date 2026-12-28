#!/usr/bin/env python3
"""Render the two study-guide diagrams as PNGs (matplotlib only)."""
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = pathlib.Path(__file__).resolve().parent.parent  # repo root
OUT.mkdir(parents=True, exist_ok=True)

INK = "#1b2330"; BLUE = "#2563eb"; GREEN = "#0a8f5b"; RED = "#c2410c"
GREY = "#6b7280"; LBLUE = "#e8f0fe"; LGREEN = "#e7f6ee"; LRED = "#fdeee3"; LGREY = "#f1f3f5"

def box(ax, x, y, w, h, text, fc, ec, fs=12, weight="normal", tc=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.05",
                                linewidth=1.6, edgecolor=ec, facecolor=fc, mutation_aspect=1))
    ax.text(x + w/2, y + h/2, text, ha="center", va="center", fontsize=fs,
            color=tc or INK, weight=weight, wrap=True)

def arrow(ax, x1, y1, x2, y2, color=GREY, lw=2.0, style="-|>"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=16,
                                 linewidth=lw, color=color, shrinkA=2, shrinkB=2))

# ---------- Diagram 1: PUCT score ----------
fig, ax = plt.subplots(figsize=(11, 6.5)); ax.set_xlim(-0.35, 11.35); ax.set_ylim(-0.15, 6.45); ax.axis("off")
ax.text(5.5, 6.05, "How MuZero picks a branch inside the search: the PUCT score",
        ha="center", va="center", fontsize=15.5, weight="bold", color=INK)
box(ax, 2.4, 4.7, 6.2, 0.72, "score(s, a)  =  Q(s, a)   +   U(s, a)", LGREY, INK, fs=14, weight="bold")
arrow(ax, 4.3, 4.7, 2.55, 3.95, GREEN); arrow(ax, 6.7, 4.7, 8.45, 3.95, BLUE)
box(ax, 0.3, 2.35, 4.5, 1.6,
    "Q(s, a)  —  EXPLOIT\n\nmean value actually measured\nunder this action so far.\nHigher Q  →  more attractive.",
    LGREEN, GREEN, fs=12.5, tc=GREEN)
box(ax, 6.2, 2.35, 4.5, 1.6,
    "U(s, a)  —  EXPLORE\n\nP(s,a) ·  √ΣN(s,b) / (1+N(s,a))  ·  C\n\nbig for rarely-tried actions;\nshrinks as N(s,a) grows.",
    LBLUE, BLUE, fs=12.5, tc=BLUE)
ax.text(8.45, 2.0, "P(s,a) = prior from the policy head f", ha="center", va="top", fontsize=10.5, color=GREY, style="italic")
ax.text(2.55, 2.0, "(what the search has learned)", ha="center", va="top", fontsize=10.5, color=GREY, style="italic")
# dial
arrow(ax, 1.2, 1.2, 9.8, 1.2, INK, lw=2.4)
ax.text(1.2, 1.5, "early in search", ha="left", va="bottom", fontsize=11, color=BLUE, weight="bold")
ax.text(1.2, 0.9, "trust the prior  P", ha="left", va="top", fontsize=10.5, color=BLUE)
ax.text(9.8, 1.5, "later", ha="right", va="bottom", fontsize=11, color=GREEN, weight="bold")
ax.text(9.8, 0.9, "trust the measured value  Q", ha="right", va="top", fontsize=10.5, color=GREEN)
ax.text(5.5, 0.35, "exploration scale:  C = c₁ + log((ΣN(s,b) + c₂ + 1) / c₂),   c₁ = 1.25,  c₂ = 19652",
        ha="center", va="bottom", fontsize=10, color=GREY)
fig.savefig(OUT / "puct_score.png", dpi=150, bbox_inches="tight", pad_inches=0.35, facecolor="white"); plt.close(fig)

# ---------- Diagram 2: AlphaZero vs MuZero ----------
fig, ax = plt.subplots(figsize=(11.5, 6.9)); ax.set_xlim(-0.35, 11.85); ax.set_ylim(-0.2, 6.85); ax.axis("off")
ax.text(5.75, 6.5, "AlphaZero vs MuZero: where the search tree lives",
        ha="center", va="center", fontsize=15.5, weight="bold", color=INK)
# AlphaZero row
ax.text(0.2, 5.55, "AlphaZero", ha="left", va="center", fontsize=13, weight="bold", color=RED)
ax.text(0.2, 5.15, "rules GIVEN", ha="left", va="center", fontsize=10, color=GREY, style="italic")
box(ax, 2.2, 4.95, 2.0, 0.8, "observation\n(real board)", "white", INK, fs=11)
box(ax, 5.0, 4.95, 2.4, 0.8, "REAL rules engine\n(perfect simulator)", LRED, RED, fs=11, tc=RED)
box(ax, 8.4, 4.95, 2.2, 0.8, "real next state", "white", INK, fs=11)
arrow(ax, 4.2, 5.35, 5.0, 5.35, RED); arrow(ax, 7.4, 5.35, 8.4, 5.35, RED)
arrow(ax, 9.5, 4.95, 9.5, 4.45, RED); arrow(ax, 9.5, 4.45, 6.2, 4.45, RED); arrow(ax, 6.2, 4.45, 6.2, 4.95, RED)
ax.text(7.8, 4.32, "MCTS expands over REAL states", ha="center", va="top", fontsize=10, color=RED, style="italic")
# divider
ax.plot([0.2, 11.3], [3.75, 3.75], color="#d0d4da", lw=1.2, ls="--")
# MuZero row
ax.text(0.2, 3.2, "MuZero", ha="left", va="center", fontsize=13, weight="bold", color=BLUE)
ax.text(0.2, 2.8, "rules LEARNED", ha="left", va="center", fontsize=10, color=GREY, style="italic")
box(ax, 2.3, 2.55, 1.7, 0.85, "observations\no₁ … oₜ", "white", INK, fs=10.5)
box(ax, 4.5, 2.55, 1.0, 0.85, "h", LGREEN, GREEN, fs=15, weight="bold", tc=GREEN)
box(ax, 5.9, 2.55, 1.3, 0.85, "s⁰\nlatent root", LBLUE, BLUE, fs=10.5, tc=BLUE)
box(ax, 7.6, 2.55, 1.0, 0.85, "g", LBLUE, BLUE, fs=15, weight="bold", tc=BLUE)
box(ax, 9.0, 2.55, 1.4, 0.85, "s¹, s² …\nlatent", LBLUE, BLUE, fs=10.5, tc=BLUE)
arrow(ax, 4.0, 2.97, 4.5, 2.97, GREEN); arrow(ax, 5.5, 2.97, 5.9, 2.97, BLUE)
arrow(ax, 7.2, 2.97, 7.6, 2.97, BLUE); arrow(ax, 8.6, 2.97, 9.0, 2.97, BLUE)
arrow(ax, 10.1, 2.55, 10.1, 2.1, BLUE); arrow(ax, 10.1, 2.1, 8.1, 2.1, BLUE); arrow(ax, 8.1, 2.1, 8.1, 2.55, BLUE)
ax.text(9.3, 2.02, "MCTS expands over LATENT states\n(no simulator)", ha="center", va="top", fontsize=10, color=BLUE, style="italic")
box(ax, 5.4, 1.05, 2.3, 0.7, "f  →  (policy p, value v)", LGREY, INK, fs=10)
arrow(ax, 6.55, 2.55, 6.55, 1.75, GREY, lw=1.6)
ax.text(0.2, 0.5, "h = representation (encode)   ·   g = dynamics (learned transition + reward)   ·   f = prediction (policy + value)",
        ha="left", va="center", fontsize=9.8, color=GREY)
ax.text(0.2, 0.12, "Key difference: AlphaZero plans with a REAL simulator; MuZero plans inside a LEARNED latent model and never reconstructs pixels.",
        ha="left", va="center", fontsize=10, color=INK, weight="bold")
fig.savefig(OUT / "alphazero_vs_muzero.png", dpi=150, bbox_inches="tight", pad_inches=0.35, facecolor="white"); plt.close(fig)

print("WROTE:", OUT / "puct_score.png", "|", OUT / "alphazero_vs_muzero.png")
