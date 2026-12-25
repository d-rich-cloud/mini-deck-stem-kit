// MINI-DECK interior parts for the Harbor Freight APACHE 2800 case
// Parametric OpenSCAD 2021.01+. Units: mm.
// Cyberdeck STEM program - draft for prototype test fit, Dec 24, 2026.
//
// Render one part:  openscad -D 'part="screen_tray"' -o screen_tray.stl cyberdeck_parts.scad
// All parts:        bash build_all.sh
// Every part fits a 256 x 256 mm print bed (Elegoo Centauri Carbon).

part = "screen_tray";
// screen_tray | screen_bezel | keyboard_end_left | keyboard_end_right |
// battery_cradle | cable_clip | cable_comb | coupon_case | assembly

/* ======================= Parameters ======================= */
/* Case: Harbor Freight APACHE 2800. Interior 11-7/8 x 9 x 5-5/16 in
   = 301.6 x 228.6 x 134.9 mm (Harbor Freight product page).
   The split between lid depth and base depth is NOT published.
   Measure the real case and update before printing a cohort. */
case_len      = 301.6;   // inside, long side
case_wid      = 228.6;   // inside, short side
case_depth    = 134.9;   // inside, total depth, lid closed
case_corner_r = 16.0;    // ASSUMED (a foam maker lists 0.625 in); check with coupon_case
fit_clear     = 1.5;     // gap per side between printed parts and case walls

/* Touch Display 2, 7" (Raspberry Pi product brief drawing) */
disp_l = 189.32;  disp_w = 120.24;  disp_t = 15.0;   // thickness approx.
disp_clear = 0.6;

/* Official Raspberry Pi keyboard (product brief) */
kb_l = 284.80;  kb_w = 121.61;  kb_t = 20.34;  kb_clear = 1.0;

/* PiPower 5 battery pack: 7.4 V 2-cell 18650 pack on an acrylic base
   (whole stack 85 x 56 x 65 mm incl. Pi, Raspberry Pi magazine).
   Pack-only size is NOT published: MEASURE IT and change these three. */
batt_l = 85.0;  batt_w = 56.0;  batt_h = 22.0;

/* Print */
plate_t = 2.4;  wall = 2.0;
$fn = 48;

module rrect(l, w, r, h) {
    linear_extrude(h) offset(r=r) offset(delta=-r) square([l, w], center=true);
}

/* ============ 1. Pi 5 + screen mounting plate ============
   Back tray: the display drops in face-up; the Pi 5 and PiPower 5 HAT sit
   behind it in the tray. Front bezel screws on with 8 x M2.5 (the display box includes eight M2.5 screws) and traps the display.
   Openings in the short side walls let USB, Ethernet and charging cables out. */
tray_l = disp_l + 2*disp_clear + 2*wall + 8;    // 203.3
tray_w = disp_w + 2*disp_clear + 2*wall + 8;    // 134.2
tray_depth = 32.0;                              // inside depth behind the display

function bezel_pts() = [
    [ tray_l/2 - 4,  tray_w/2 - 4], [-tray_l/2 + 4,  tray_w/2 - 4],
    [ tray_l/2 - 4, -tray_w/2 + 4], [-tray_l/2 + 4, -tray_w/2 + 4],
    [ 0,  tray_w/2 - 2.2], [0, -tray_w/2 + 2.2],
    [ tray_l/2 - 2.2, 0], [-tray_l/2 + 2.2, 0]];

module screen_tray() {
    il = disp_l + 2*disp_clear;  iw = disp_w + 2*disp_clear;
    difference() {
        union() {
            rrect(tray_l, tray_w, 4, plate_t);
            difference() {
                rrect(tray_l, tray_w, 4, plate_t + tray_depth);
                translate([0, 0, plate_t]) rrect(il, iw, 2, tray_depth + 1);
            }
        }
        for (x = [-48, 48]) translate([x, 0, -1]) rrect(72, 96, 4, plate_t + 2);
        translate([0, 0, -1]) rrect(12, 96, 3, plate_t + 2);
        for (sx = [-1, 1]) translate([sx*tray_l/2, 0, plate_t + 6 + tray_depth/2])
            cube([2*wall + 4, 60, tray_depth], center=true);
        for (p = bezel_pts()) translate([p[0], p[1], plate_t + tray_depth - 10])
            cylinder(d=2.6, h=11);
    }
}

bezel_win_l = 176.0;   // ~6.6 mm border over the display edge all round
bezel_win_w = 107.0;
module screen_bezel() {
    difference() {
        rrect(tray_l, tray_w, 4, plate_t);
        translate([0, 0, -1]) rrect(bezel_win_l, bezel_win_w, 3, plate_t + 2);
        for (p = bezel_pts()) translate([p[0], p[1], -1]) {
            cylinder(d=2.9, h=plate_t + 2);
            translate([0, 0, plate_t - 1.0]) cylinder(d=5.2, h=2);
        }
    }
}

/* ============ 2. Keyboard holder: two end caps ============
   The official keyboard (284.8 mm) is longer than a 256 mm bed and nearly as
   long as the case inside, so the holder is two end caps, one on each end of
   the keyboard. Each cap is a shallow pocket with snap lips over the top edge.
   No joints and no screws. Each cap has two M3 holes to fix it to the case
   floor foam or a base plate, and two zip-tie slots. */
cap_grip   = 22.0;    // how far the cap wraps along the keyboard
cap_rim_h  = 7.0;
flange     = 4.0;     // mounting flange outside the end wall (kept small: case is only ~302 mm inside)
module keyboard_end_cap(side = -1) {
    // side = -1: cap for the LEFT end of the keyboard (pocket opens to +x)
    // side = +1: cap for the RIGHT end (pocket opens to -x)
    pk_w  = kb_w + 2*kb_clear;
    out_w = pk_w + 2*wall;
    out_l = flange + wall + cap_grip;
    mirror([side < 0 ? 0 : 1, 0, 0])      // build the left cap, mirror for the right
    difference() {
        union() {
            difference() {
                union() {
                    rrect(out_l, out_w, 3, plate_t);
                    translate([0, 0, plate_t - 0.01]) rrect(out_l, out_w, 3, cap_rim_h);
                }
                // pocket: starts after flange + end wall, opens through the +x side
                translate([-out_l/2 + flange + wall, -pk_w/2, plate_t])
                    cube([out_l, pk_w, cap_rim_h + 1]);
            }
            // snap lips
            lip = 1.2;
            translate([-out_l/2 + flange + wall - lip, -pk_w/2, plate_t + cap_rim_h - lip])
                cube([wall + lip, pk_w, lip]);
            for (sy = [0, 1])
                translate([-out_l/2 + flange + wall + 3, sy == 0 ? -pk_w/2 - wall : pk_w/2 - lip, plate_t + cap_rim_h - lip])
                    cube([cap_grip - 6, wall + lip, lip]);
        }
        // mounting holes in the flange
        for (sy = [-1, 1]) translate([-out_l/2 + flange/2, sy*(out_w/2 - 7), -1])
            cylinder(d=3.4, h=plate_t + 2);
        // zip-tie slots in the pocket floor
        for (sy = [-1, 1]) translate([-out_l/2 + flange + wall + cap_grip/2, sy*(pk_w/2 - 14), -1])
            rrect(4, 12, 1, plate_t + 2);
    }
}

/* ============ 3. Power bank (PiPower 5 battery pack) cradle ============ */
module battery_cradle() {
    il = batt_l + 1.0;  iw = batt_w + 1.0;
    h = batt_h * 0.6 + plate_t;
    difference() {
        rrect(il + 2*wall, iw + 2*wall, 3, h);
        translate([0, 0, plate_t]) rrect(il, iw, 2, h);
        for (x = [-il/4, il/4]) translate([x, 0, -1]) rrect(5, iw - 8, 1, plate_t + 2);
        translate([il/2 + wall, 0, plate_t + (h - plate_t)/2 + 2]) cube([2*wall + 2, 14, h], center=true);
        for (sx = [-1, 1]) translate([sx*(il/2 + wall + 5), 0, -1]) cylinder(d=3.4, h=plate_t + 2);
    }
    for (sx = [-1, 1]) difference() {
        translate([sx*(il/2 + wall + 4), 0, 0]) rrect(12, 14, 3, plate_t);
        translate([sx*(il/2 + wall + 5), 0, -1]) cylinder(d=3.4, h=plate_t + 2);
    }
}

/* ============ 4. Cable clips ============ */
// Snap-in clip for one cable about 4-6 mm thick. Base sticks or screws down.
module cable_clip(cd = 5.5) {
    bt = 2.0; ct = 1.6; R = cd/2 + ct; zc = bt + R - 0.6;
    union() {
        rrect(2*R + 4, 10, 2, bt);
        translate([0, 5, 0]) rotate([90, 0, 0])
            linear_extrude(10) difference() {
                translate([0, zc]) circle(R);
                translate([0, zc]) circle(cd/2);
                translate([-cd/2 + 0.6, zc]) square([cd - 1.2, R + 1]);  // top opening
                translate([-R - 1, -R - 1]) square([2*R + 2, R + 1 - 0.3]);
            }
    }
}
module cable_comb() {   // holds 4 cables side by side
    n = 4; cd = 5.0; pitch = cd + 3.0;
    L = n*pitch + 3;
    difference() {
        rrect(L, 8, 1.5, cd + 3);
        for (i = [0 : n-1]) {
            x = -((n-1)*pitch)/2 + i*pitch;
            translate([x, 0, 3 + cd/2]) rotate([90, 0, 0]) cylinder(d=cd, h=10, center=true);
            translate([x, 0, 3 + cd/2]) cube([cd - 1.2, 10, cd + 4], center=true);
        }
    }
}

/* ============ Fit-test coupon ============ */
module coupon_case() {   // case corner: checks corner radius and clearance
    difference() {
        linear_extrude(3) offset(r=case_corner_r - fit_clear) offset(delta=-(case_corner_r - fit_clear)) square([70, 70]);
        translate([30, 30, -1]) cube([60, 60, 5]);
    }
}

/* ============ Dispatch ============ */
if (part == "screen_tray")         screen_tray();
if (part == "screen_bezel")        screen_bezel();
if (part == "keyboard_end_left")   keyboard_end_cap(-1);
if (part == "keyboard_end_right")  keyboard_end_cap(1);
if (part == "battery_cradle")      battery_cradle();
if (part == "cable_clip")          cable_clip();
if (part == "cable_comb")          cable_comb();
if (part == "coupon_case")         coupon_case();
if (part == "dims") echo(tray_l=tray_l, tray_w=tray_w);
