#!/bin/bash
# Re-export every STL from the parametric source (needs openscad)
cd "$(dirname "$0")"
for p in screen_tray screen_bezel keyboard_end_left keyboard_end_right battery_cradle cable_clip cable_comb coupon_case; do
  openscad -D "part=\"$p\"" -o stl/$p.stl src/cyberdeck_parts.scad
done
