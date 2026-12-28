# MuZero Study-Guide Assets

Diagrams embedded in the Google Doc **"MuZero & the Evolution of Game-Playing AI — Study Guide"**. This repo exists so the doc can hot-link stable image URLs and so the diagrams can be regenerated from source.

## Diagrams

### `alphazero_vs_muzero.png` — where the search tree lives

![AlphaZero vs MuZero](alphazero_vs_muzero.png)

Contrasts the two planners: AlphaZero's MCTS expands over **real** states produced by a perfect rules engine, while MuZero encodes observations with a representation network *h* into a latent root *s⁰*, unrolls a learned dynamics network *g* to latent states *s¹, s² …*, and expands MCTS entirely in latent space — no simulator, no pixel reconstruction. The prediction network *f* maps any latent state to (policy, value).

### `puct_score.png` — how MuZero picks a branch

![PUCT score](puct_score.png)

Breaks down the PUCT selection rule `score(s, a) = Q(s, a) + U(s, a)`: the exploit term *Q* (mean measured value) versus the explore term *U* (policy prior *P* scaled by visit counts and by `C = c₁ + log((ΣN(s,b) + c₂ + 1) / c₂)`), plus the early-search-vs-late-search trade-off and the standard constants `c₁ = 1.25`, `c₂ = 19652`.

## Regenerating

Both PNGs are rendered by [`scripts/generate_diagrams.py`](scripts/generate_diagrams.py) (matplotlib only, no other deps) and written to the repo root:

```sh
uv run --with matplotlib scripts/generate_diagrams.py
# or: pip install matplotlib && python scripts/generate_diagrams.py
```

The script is deterministic on a given machine — rerunning it against an unchanged script produces byte-identical PNGs. Edit the script, rerun, and commit both the script and the regenerated images together.
