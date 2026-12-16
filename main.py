"""Generates the Kitchen Candle Inspired-by Mahogany Teakwood recipe card."""

import os

ENTRY_TEXT = """Mahogany Teakwood DIY Recipe Card
(Original DIY blend inspired by Bath & Body Works public notes)

1. Scale Math & Materials
• Wax: 200.0g soy container wax
• Fragrance (9.0% load): 18.0g total
  (Rich Mahogany 7.0g, Black Teakwood 5.5g, Dark Oak 3.5g, Frosted Lavender 2.0g)
• Wick: 1 pre-tabbed CD-10 cotton wick (2.5g)
• Vessel: 10 oz glass jar (~75mm ID for proper headroom)
• Pourable mass: 218.0g

2. Step-by-Step Instructions
1. Prep: Secure wick tab to center of clean dry jar; hold top upright with a wick bar.
2. Melt: Heat wax gently in a double boiler to 85°C (185°F).
3. Mix: Cool wax to 68°C (154°F), add weighed fragrance, stir gently 2 min.
4. Pour: Pour slowly at 58°C (136°F). Let set undisturbed 24h at room temp.
5. Cure: Cure covered for 14 days before burning.

3. Safety Note
Trim wick to 5mm (1/4 in) before each burn. Burn on flat heat-safe surface away from drafts, never leave unattended, max 4h, and stop when 12mm (1/2 in) of wax remains."""

def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Successfully wrote entry to {out_path} (len={len(ENTRY_TEXT)})")
    except Exception as e:
        fallback_path = "entry.txt"
        print(f"Failed to write to {out_dir} ({e}), falling back to {fallback_path}")
        with open(fallback_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Successfully wrote entry to {fallback_path} (len={len(ENTRY_TEXT)})")

if __name__ == "__main__":
    main()
