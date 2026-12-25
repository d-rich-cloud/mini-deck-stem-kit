# MINI-DECK printed interior parts: files, sources and print settings

Draft for review, Dec 24, 2026. Nothing has been test-printed yet. Fit is checked on paper from published dimensions only.

## Case: Harbor Freight APACHE 2800 (item 64551, black; 58655, orange)

| Measurement | Value | Source |
|---|---|---|
| Interior length x width x depth | 11-7/8 x 9 x 5-5/16 in (301.6 x 228.6 x 134.9 mm) | Harbor Freight product page |
| Lid depth vs base depth | Not published | Measure a real case |
| Corner radius | About 16 mm (assumed) | A foam maker lists 0.625 in; check with `coupon_case.stl` |

Component sizes used: Touch Display 2 7" 189.32 x 120.24 mm (Raspberry Pi product brief drawing); official keyboard 284.80 x 121.61 x 20.34 mm (product brief); PiPower 5 stack 85 x 56 x 65 mm including the Pi (Raspberry Pi magazine). The battery pack size on its own is not published, so the cradle uses 85 x 56 x 22 mm as a placeholder. **Measure the pack and edit `batt_l`, `batt_w`, `batt_h`.**

## Existing open models checked

| Model | Link | License | Why it was not used |
|---|---|---|---|
| Apache 2800 Plate & Dividers (laser-cut template) | https://www.thingiverse.com/thing:6679641 | CC BY-NC | Laser-cut divider template, not a cyberdeck mount; non-commercial license |
| Apache 2800 Organizer | https://www.printables.com/model/527112-apache-2800-organizer | Not shown on fetched page | General organizer split for a small printer |
| Apache 2800 Insert Blank | https://www.printables.com/model/890474-apache-2800-insert-blank | Not shown on fetched page | Blank insert, author says dimensions are "pretty close" |
| Apache 2800 Boombox insert | https://makerworld.com/en/models/2151069-apache-2800-boombox-all-in-one-insert-modular | MakerWorld Exclusive License | Speaker insert; exclusive license |
| Raspberry Pi Touch Display 2 Rear Mounting Bracket | https://www.printables.com/model/1445409-raspberry-pi-tou | CC BY-NC 4.0 | For flush wall mounting; non-commercial |
| Touch Display 2 / Pi 5 case | https://www.thingiverse.com/thing:7333133 | CC BY-SA | Enclosed case, not sized for the Apache or the PiPower 5 stack |
| Wall mount for Touch Display 2 | https://www.printables.com/model/1602197-wall-mo | Not shown on fetched page | Wall mount |

No open model found holds the Touch Display 2 + Pi 5 + PiPower 5, the keyboard or the battery pack inside an Apache 2800. All parts below are original parametric designs, so there are no third-party license limits. (The MINI-DECK program can share them freely.)

## Files

| Part | STL | Qty per kid | Size (mm) | Notes |
|---|---|---|---|---|
| Screen tray (Pi 5 + screen mounting plate, back) | `stl/screen_tray.stl` | 1 | 202.5 x 133.4 x 34.4 | Display drops in face-up; Pi 5 and PiPower 5 HAT sit behind it; floor windows for airflow; openings in the short side walls for cables |
| Screen bezel (front) | `stl/screen_bezel.stl` | 1 | 202.5 x 133.4 x 2.4 | Window 176 x 107 mm; 8 x M2.5 screws (the display box includes eight M2.5 screws) into 2.6 mm pilot holes in the tray walls |
| Keyboard end cap, left | `stl/keyboard_end_left.stl` | 1 | 28.0 x 127.6 x 9.4 | Slides over the left end of the keyboard; snap lips hold it; 2 mounting holes, 2 zip-tie slots |
| Keyboard end cap, right | `stl/keyboard_end_right.stl` | 1 | 28.0 x 127.6 x 9.4 | Mirror of the left cap |
| Battery cradle | `stl/battery_cradle.stl` | 1 | 110.0 x 61.0 x 15.6 | Holds the PiPower 5 battery pack; strap slots; cable notch; 2 mounting ears |
| Cable clip | `stl/cable_clip.stl` | 4 | 12.7 x 10.0 x 9.5 | Snap-in clip for cables about 4-6 mm thick |
| Cable comb | `stl/cable_comb.stl` | 1 | 35.0 x 8.0 x 8.0 | Holds up to 4 cables side by side |
| Case corner fit coupon | `stl/coupon_case.stl` | prototype only | 70 x 70 x 3 | Checks corner radius and clearance in the real case |

Source: `src/cyberdeck_parts.scad` (parametric; set `part="..."` or run `./build_all.sh` to re-export all STLs; needs OpenSCAD).
Layout drawings (to scale): `png/layout_base.png`, `png/layout_lid.png`, `png/layout_side.png`. Renders of each part: `png/<part>.png`.

Every part fits the 256 x 256 mm bed of the Elegoo Centauri Carbon. The keyboard is 284.8 mm long, too long for one tray on that bed, so it is held by two end caps instead.

## Layout in the case

- **Lid:** screen plate (202.5 x 133.4 mm, about 37 mm deep with bezel), fixed to the lid or its foam.
- **Base:** keyboard with end caps along the front (about 298.8 mm overall, in a 301.6 mm case: tight, about 1.4 mm spare). Behind it, about 95 mm of depth is left for the battery cradle and storage (breadboard, jumpers, parts, power supply in the pick-and-pull foam).
- **Unknown:** how the 134.9 mm depth splits between lid and base. If the lid is shallower than about 37 mm, the screen plate will rest on the keyboard when the case is closed. Measure first.

## Print settings

| Setting | PLA (default) | PETG (tougher, better in a hot car) |
|---|---|---|
| Layer height | 0.20 mm | 0.20 mm |
| Walls / perimeters | 2 | 3 |
| Top / bottom layers | 4 / 3 | 4 / 3 |
| Infill | 15% (gyroid or grid) | 20% |
| Supports | None needed (all parts print flat; snap lips and clip openings are small bridges) | None needed |
| Brim | Optional on the screen tray and bezel to stop corner lift | Recommended |
| Orientation | As exported: flat face on the bed | Same |
| Nozzle / bed | Follow the filament maker's PLA range (typically about 200-220 °C / 60 °C) | Follow the filament maker's PETG range |

Screen bezel: print face-down so the visible side is smooth.

## Estimated filament and time per kid (PrusaSlicer 2.9.2, 0.2 mm, 2 walls, 15% infill, no supports)

| Part | Qty | Filament (cm3) | Filament (g PLA) | Time, fast speeds | Time, default speeds |
|---|---|---|---|---|---|
| Screen tray | 1 | 69.64 | 86.4 | 3 h 48 m | 7 h 24 m |
| Screen bezel | 1 | 13.18 | 16.3 | 43 m | 1 h 47 m |
| Keyboard end cap, left | 1 | 8.78 | 10.9 | 28 m | 1 h 05 m |
| Keyboard end cap, right | 1 | 8.78 | 10.9 | 28 m | 1 h 05 m |
| Battery cradle | 1 | 15.56 | 19.3 | 45 m | 1 h 48 m |
| Cable clip | 4 | 1.84 | 2.3 | 21 m | 25 m |
| Cable comb | 1 | 1.33 | 1.6 | 13 m | 17 m |
| **Total per kid** | 11 | **119.1** | **about 148 g** | **about 6 h 45 m** | **about 13 h 50 m** |
| **Total for 10 kids** | 110 | 1,191 | about 1.48 kg | about 67.5 printer-hours | about 138 printer-hours |

"Fast speeds" assumes about 150 mm/s perimeters and 200 mm/s infill, typical of a fast CoreXY printer; real times depend on David's slicer profile. Grams assume PLA at 1.24 g/cm3; add 5-10% for brims and purge. With two printers, 10 kids is roughly 34 hours of printing at fast speeds. Filament is donated by David at first, so it is $0.00 per kid.

## Before printing a cohort

1. Measure the real Apache 2800: inside length, width, total depth, lid depth, base depth, corner radius.
2. Measure the PiPower 5 battery pack; update `batt_l`, `batt_w`, `batt_h`.
3. Print `coupon_case.stl` and check it in a corner of the case.
4. Print one full set, test-fit the display, Pi 5, PiPower 5 HAT and pack, keyboard and cables, then adjust parameters.
5. Check that the display's GPIO power cable can reach the PiPower 5 pass-through header inside the tray.
