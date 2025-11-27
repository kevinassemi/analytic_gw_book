# Playful 3D Chess Prototype

This prototype translates the family-friendly 3D chess concept into a runnable outline using the [Ursina](https://www.ursinaengine.org/) game engine. It focuses on conveying the tone, piece themes, and core interactions without full chess rules.

## Concept Highlights
- Whimsical, nonviolent captures where pieces tag and beam away opponents.
- Bright, emissive tiles with subtle glow on hover.
- Friendly piece names: Team Captain, Lead Strategist, Hover-Horse GPU, Rocket Tower, Field Farmer, and classic Pawns.
- Quick capture vignettes (color pulses and floating text) to keep the pace upbeat.

## Running the Prototype
1. Install dependencies (Python 3.9+ recommended):
   ```bash
   pip install ursina
   ```
2. Launch the scene:
   ```bash
   python main.py
   ```
3. Click a piece to select it, then click a tile to move. If the tile is occupied by an opponent, the piece will tag them out with a brief animation.

> **Note:** This is a sandbox to visualize the style and interactions. It does not enforce full chess movement rules yet; movement ranges are intentionally open to encourage experimentation.

## Next Steps
- Add legal move validation per piece type.
- Replace placeholder colors with toon-shaded meshes and simple rigs.
- Add camera presets (orbit, top-down snap, cinematic capture).
- Introduce a “cheer meter” UI bar that fills on captures and unlocks a one-time sprint move.
