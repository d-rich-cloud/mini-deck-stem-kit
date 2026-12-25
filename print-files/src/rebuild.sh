#!/bin/bash
cd /workspace/cyberdeck-stem-kit/print-files
rm -f gcode/*
FAST="--perimeter-speed 150 --external-perimeter-speed 100 --infill-speed 200 --solid-infill-speed 150 --top-solid-infill-speed 120 --travel-speed 300 --first-layer-speed 50"
COMMON="--center 128,128 --bed-shape 0x0,256x0,256x256,0x256 --layer-height 0.2 --first-layer-height 0.2 --fill-density 15% --perimeters 2 --filament-diameter 1.75 --nozzle-diameter 0.4"
for p in screen_tray screen_bezel keyboard_end_left keyboard_end_right battery_cradle cable_clip cable_comb coupon_case; do
  openscad -D "part=\"$p\"" -o stl/$p.stl src/cyberdeck_parts.scad 2>&1 | grep -iE 'error|warn'
  openscad -D "part=\"$p\"" --render -o png/$p.png --imgsize=900,700 --colorscheme=Tomorrow --viewall --autocenter src/cyberdeck_parts.scad 2>/dev/null
  prusa-slicer --export-gcode -o gcode/$p.gcode $COMMON $FAST stl/$p.stl >/dev/null 2>&1
  prusa-slicer --export-gcode -o gcode/slow_$p.gcode $COMMON stl/$p.stl >/dev/null 2>&1
  echo "== $p | fast: $(grep -E 'filament used \[cm3\]|estimated printing time' gcode/$p.gcode | tr '\n' ' ') | default: $(grep 'estimated printing time' gcode/slow_$p.gcode)"
done
../.venv/bin/python - <<'EOF'
import trimesh, glob, os
for f in sorted(glob.glob('stl/*.stl')):
    m = trimesh.load(f)
    print(os.path.basename(f), 'wt', m.is_watertight, 'bodies', m.body_count, 'bbox', [round(float(x),1) for x in m.extents])
EOF
cat > build_all.sh <<'EOF'
#!/bin/bash
# Re-export every STL from the parametric source (needs openscad)
cd "$(dirname "$0")"
for p in screen_tray screen_bezel keyboard_end_left keyboard_end_right battery_cradle cable_clip cable_comb coupon_case; do
  openscad -D "part=\"$p\"" -o stl/$p.stl src/cyberdeck_parts.scad
done
EOF
chmod +x build_all.sh
ls stl
