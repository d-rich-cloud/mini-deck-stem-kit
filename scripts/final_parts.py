import os
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs") + os.sep
PS = "https://www.pishop.us/product/"
# part, qty, exact product, vendor, link, unit price, stock/status, default flag, alternates, notes
rows = [
 ["Computer board", 1, "Raspberry Pi 5 4GB (SC1111)", "PiShop.us", PS+"raspberry-pi-5-4gb/", 110.00, "In stock (894)", "", "Raspberry Pi 5 2 GB, $77.50, out of stock", ""],
 ["Touchscreen", 1, "Raspberry Pi Touch Display 2, 7\" (SC1635), with ribbon cable, GPIO power cable and M2.5 screws", "PiShop.us", PS+"raspberry-pi-touch-display-2/", 81.95, "In stock (260)", "", "Older official 7\" Raspberry Pi Touch Display, $66.00", "The 8 M2.5 screws in the box also fasten the printed bezel"],
 ["Power supply / charger", 1, "Raspberry Pi 45W USB-C Power Supply, white, US (SC1731)", "PiShop.us", PS+"raspberry-pi-45w-usb-c-power-supply-white/", 16.95, "In stock (1,283)", "Chosen by David, Dec 24", "Raspberry Pi 27W USB-C Power Supply, white or black, $12.95 (would make the kit $332.63)", "Switched from the 27W to the 45W on Dec 24, 2026: SunFounder recommends at least 32W for charging a Pi 5 on the PiPower 5"],
 ["Storage", 1, "microSD card, 128 GB, Class 10 A1, blank", "PiShop.us", PS+"microsd-card-ultra-128gb-class-10-a1-blank/", 26.95, "In stock (111)", "", "SanDisk Ultra microSD 32 GB, $13.95", "Facilitator images Raspberry Pi OS before the workshop"],
 ["Keyboard", 1, "Official Raspberry Pi Keyboard, black/grey, US (cable included)", "PiShop.us", PS+"official-raspberry-pi-keyboard-black-and-grey-us/", 21.95, "In stock, only 7 listed", "Chosen by David, Dec 24", "Riitek ultra mini wireless mouse & keyboard, $19.95 (63 listed); Rii RK200 keyboard and mouse set, $24.95 (79 listed)", "Recheck stock before ordering: only 7 official keyboards were listed on Dec 24, not enough for 10 kids. The printed end caps fit this keyboard's 284.8 x 121.6 mm size"],
 ["Battery (5V/5A for the Pi 5)", 1, "SunFounder PiPower 5 UPS HAT + battery pack, 5V/5A output (Power Supply option: None)", "Amazon (sold by SunFounderDirect, ships from Amazon)", "https://www.amazon.com/dp/B0DCZ56KNT", 34.99, "In stock on Amazon", "", "SunFounder store: $34.99 but SOLD OUT on Dec 24. Micro Center: $35.99, in-store pickup only", "SunFounder's own store showed Sold out on Dec 24, 2026; Amazon listing showed In Stock at the same price"],
 ["Sensor: breadboard", 1, "Full-size breadboard, 830 points", "PiShop.us", PS+"full-sized-breadboard-830-points/", 6.45, "In stock (160)", "Default (starter set)", "Waveshare Sensors Pack, $49.95 (only 3 listed); PiShop 37-in-1 Sensor Kit V4.0, $69.95", "Starter sensor set, $13.85 total"],
 ["Sensor: jumper wires", 1, "Male-to-female jumper wires, 40 pcs", "PiShop.us", PS+"male-to-female-jumper-cable-x-40-20cm/", 2.95, "In stock (79)", "Default (starter set)", "", "Starter sensor set"],
 ["Sensor: LED", 1, "Red 5 mm LED, 1 pc", "PiShop.us", PS+"super-bright-red-5mm-led/", 0.95, "In stock (335)", "Default (starter set)", "", "Starter sensor set"],
 ["Sensor: resistor", 1, "330 ohm resistors, pack of 10 (1 needed)", "PiShop.us", PS+"resistor-330-ohm-16w-5-axial-pack-of-10/", 0.95, "In stock (97)", "Default (starter set)", "", "Starter sensor set"],
 ["Sensor: button", 1, "Tactile push buttons, pack of 20 (1 needed)", "PiShop.us", PS+"tactile-button-switch-6mm-20-pack/", 2.55, "In stock (46)", "Default (starter set)", "", "Starter sensor set"],
 ["Outer case", 1, "Harbor Freight APACHE 2800 Weatherproof Protective Case, Medium, Black (item 64551)", "Harbor Freight", "https://www.harborfreight.com/2800-weatherproof-protective-case-medium-black-64551.html", 29.99, "Price unchanged Dec 24; local store stock not checked", "", "Same case in orange (item 58655), same price; Apache 3800, $39.99, in-store only", "Interior 11-7/8 x 9 x 5-5/16 in (about 302 x 229 x 135 mm); pick-and-pull foam included"],
 ["Printed interior parts", 1, "Screen tray + bezel, 2 keyboard end caps, battery cradle, 4 cable clips, 1 cable comb (STL files in print-files/)", "David's two Elegoo Centauri Carbon printers", "", 0.00, "Not yet test-printed", "", "", "About 150 g PLA/PETG per kid; filament donated by David at first, so $0.00 per kid"],
]
radio = ["Optional radio add-on", 1, "Heltec WiFi LoRa 32 V3, 915 MHz, no case", "Heltec (maker)", "https://heltec.org/project/wifi-lora-32-v3/", 18.90, "In stock", "Default: optional add-on, not in the standard kit", "Same board with shell, $20.90", "Choose the 915 MHz band for the US"]

total = round(sum(r[5]*r[1] for r in rows), 2)
total_radio = round(total + radio[5], 2)
hdr = ["#", "Part", "Qty per kid", "Exact product", "Vendor", "Vendor link", "Unit price (USD)", "Per kid (USD)", "Per 10 kids (USD)", "Stock / status (checked Dec 24, 2026)", "Default?", "Alternates", "Notes"]

wb = Workbook(); ws = wb.active; ws.title = "Parts list"
ws.append(["MINI-DECK Cyberdeck STEM kit: final parts list (draft for review, Dec 24, 2026)"]); ws["A1"].font = Font(bold=True, size=14)
ws.append(["Prices are vendor list prices in USD before tax and shipping. Links checked Dec 24, 2026. Items marked Default were still open and use the choice noted. Filament for printed parts is donated by David at first ($0)."])
ws.append([])
ws.append(hdr)
hfill = PatternFill("solid", fgColor="1F4E79"); thin = Side(style="thin", color="999999")
for c in ws[4]:
    c.font = Font(bold=True, color="FFFFFF"); c.fill = hfill; c.alignment = Alignment(wrap_text=True, vertical="center")
csv_rows = [hdr]
def add(i, r, fill=None):
    per = round(r[5]*r[1], 2)
    line = [i, r[0], r[1], r[2], r[3], r[4], r[5], per, round(per*10, 2), r[6], r[7], r[8], r[9]]
    ws.append(line); csv_rows.append(line)
    n = ws.max_row
    if r[4]:
        ws.cell(n, 6).hyperlink = r[4]; ws.cell(n, 6).font = Font(color="0563C1", underline="single")
    for col in (7, 8, 9): ws.cell(n, col).number_format = '"$"#,##0.00'
    if fill:
        for c in ws[n]: c.fill = PatternFill("solid", fgColor=fill)
    if r[7].startswith("Default"):
        ws.cell(n, 11).fill = PatternFill("solid", fgColor="FFF2CC")

for i, r in enumerate(rows, 1): add(i, r)
def total_row(label, v, fill="D9E1F2"):
    ws.append(["", label, "", "", "", "", "", v, round(v*10, 2)])
    n = ws.max_row
    for c in ws[n]: c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor=fill)
    for col in (8, 9): ws.cell(n, col).number_format = '"$"#,##0.00'
    csv_rows.append(["", label, "", "", "", "", "", v, round(v*10, 2), "", "", "", ""])
total_row("Standard kit total per kid", total)
add("opt", radio, fill="F2F2F2")
total_row("Standard kit + optional radio", total_radio)
ws.append([])
csv_rows.append([])

notes = [
 "Defaults picked for open items: keyboard = official Raspberry Pi keyboard ($21.95); starter sensors = breadboard + jumpers + LED + resistor + button ($13.85); radio = optional add-on, not in the standard kit (+$18.90). Power supply = official 45W, chosen by David on Dec 24, 2026.",
 "Change on Dec 24, 2026 (afternoon): power supply switched from the 27W ($12.95) to the 45W ($16.95), so the standard kit is now $%.2f per kid ($%.2f with radio), up from $332.63 ($351.53). The PiPower 5 is sold out at SunFounder's store but in stock on Amazon at the same $34.99." % (total, total_radio),
  "Target age range: 10-14 (David, Dec 24, 2026).",
 "Keyboard: David chose to keep the official Raspberry Pi keyboard (Dec 24, 2026). Recheck stock before ordering: only 7 were listed on Dec 24, which is not enough for 10 kids. A different keyboard changes the printed end caps (edit kb_l / kb_w in the OpenSCAD file).",
 "Battery: the PiPower 5 is a HAT on the Pi's GPIO header behind the screen. It has not been test-fitted with the Touch Display 2 power cable or the printed tray.",
 "Case fit is checked on paper from published dimensions only. Lid vs base depth is not published. Print and test one prototype before a cohort.",
 "Shared classroom items (not per kid): USB microSD reader $2.95; PLA filament 1 kg black $15.95 (reference price; donated by David at first); micro-HDMI to HDMI cable $6.45.",
 "No purchases have been made. Re-check prices and stock before ordering.",
]
for t in notes:
    ws.append([t]); csv_rows.append([t])
widths = [5, 24, 8, 50, 20, 45, 10, 10, 12, 26, 22, 40, 40]
for i, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(i)].width = w
for row in ws.iter_rows(min_row=4, max_row=ws.max_row):
    for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
ws.freeze_panes = "C5"

# Alternates sheet
wa = wb.create_sheet("Alternates and options")
wa.append(["Option", "Vendor", "Link", "Price (USD)", "Kit total per kid if used (USD)", "Notes"])
for c in wa[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = hfill
alts = [
 ["Raspberry Pi 27W USB-C Power Supply, white, US (previous choice)", "PiShop.us", PS+"raspberry-pi-27w-usb-c-power-supply-white-us/", 12.95, round(total - 16.95 + 12.95, 2), "Replaced by the 45W on Dec 24, 2026; -$4.00 if used, but below SunFounder's 32W+ charging recommendation"],
 ["Raspberry Pi 27W USB-C Power Supply, black", "PiShop.us", PS+"raspberry-pi-27w-usb-c-power-supply-black-us/", 12.95, round(total - 16.95 + 12.95, 2), "Same price as white 27W"],
 ["Riitek ultra mini wireless mouse & keyboard", "PiShop.us", PS+"riitek-ultra-mini-wireless-mouse-keyboard/", 19.95, round(total - 21.95 + 19.95, 2), "Keyboard alternate; end caps would need resizing"],
 ["Rii keyboard and mouse set RK200, US", "PiShop.us", PS+"rii-keyboard-and-mouse-set-rk200-us-92te/", 24.95, round(total - 21.95 + 24.95, 2), "Keyboard alternate; end caps would need resizing"],
 ["SanDisk Ultra microSD 32 GB", "PiShop.us", PS+"microsd-card-32-gb-class-10-blank/", 13.95, round(total - 26.95 + 13.95, 2), "Less room for the offline library"],
 ["Waveshare Sensors Pack", "PiShop.us", PS+"waveshare-sensors-pack/", 49.95, round(total - 13.85 + 49.95, 2), "Replaces the starter sensor set; only 3 listed"],
 ["PiShop 37-in-1 Sensor Kit V4.0", "PiShop.us", PS+"sensor-kit-v4-0-for-raspberry-pi/", 69.95, round(total - 13.85 + 69.95, 2), "Replaces the starter sensor set"],
 ["Heltec V3 with shell", "Heltec", "https://heltec.org/project/wifi-lora-32-v3/", 20.90, round(total + 20.90, 2), "Radio add-on with case"],
 ["SunFounder PiPower 5 at SunFounder store", "SunFounder", "https://www.sunfounder.com/products/sunfounder-raspberry-pi-4-ups-power-supply", 34.99, total, "Sold out on Dec 24, 2026"],
 ["SunFounder PiPower 5 at Micro Center", "Micro Center", "https://www.microcenter.com/quickview/708124/sunfounder-pipower-5-5v-5a-ups-hat-power-supply", 35.99, round(total - 34.99 + 35.99, 2), "In-store pickup only"],
 ["APACHE 2800, orange (item 58655)", "Harbor Freight", "https://www.harborfreight.com/2800-weatherproof-protective-case-medium-orange-58655.html", 29.99, total, "Same case, different color"],
 ["Brass screw and stand-off set, M2.5, 180 pcs (shared)", "PiShop.us", PS+"black-nylon-screw-and-stand-off-set-m2-5-380-pieces/".replace("black-nylon-screw-and-stand-off-set-m2-5-380-pieces", "brass-screw-and-stand-off-set-m2-5-180-pieces"), 12.95, "", "Shared spare screws if the display's 8 screws are not enough"],
 ["USB microSD card reader (shared)", "PiShop.us", PS+"usb-2-0-keychain-micro-sd-card-reader/", 2.95, "", "For imaging cards"],
 ["PLA filament, 1 kg, black (shared, reference)", "PiShop.us", PS+"pla-1-75mm-filament-black-1kg/", 15.95, "", "Donated by David at first; about 150 g per kid"],
]
for a in alts:
    wa.append(a); n = wa.max_row
    wa.cell(n, 3).hyperlink = a[2]; wa.cell(n, 3).font = Font(color="0563C1", underline="single")
    for col in (4, 5): wa.cell(n, col).number_format = '"$"#,##0.00'
for i, w in enumerate([48, 14, 60, 11, 18, 55], 1): wa.column_dimensions[get_column_letter(i)].width = w

# Print estimates sheet
wp = wb.create_sheet("Printed parts")
wp.append(["Printed part", "Qty per kid", "STL file", "Size (mm)", "Filament per piece (cm3)", "Filament per piece (g PLA)", "Est. time per piece (fast speeds)", "Est. time per piece (default speeds)"])
for c in wp[1]: c.font = Font(bold=True, color="FFFFFF"); c.fill = hfill
pp = [
 ["Screen tray (back half of the Pi 5 + screen plate)", 1, "stl/screen_tray.stl", "202.5 x 133.4 x 34.4", 69.64, "3 h 48 m", "7 h 24 m"],
 ["Screen bezel (front half)", 1, "stl/screen_bezel.stl", "202.5 x 133.4 x 2.4", 13.18, "43 m", "1 h 47 m"],
 ["Keyboard end cap, left", 1, "stl/keyboard_end_left.stl", "28.0 x 127.6 x 9.4", 8.78, "28 m", "1 h 05 m"],
 ["Keyboard end cap, right", 1, "stl/keyboard_end_right.stl", "28.0 x 127.6 x 9.4", 8.78, "28 m", "1 h 05 m"],
 ["Battery cradle (PiPower 5 pack)", 1, "stl/battery_cradle.stl", "110.0 x 61.0 x 15.6", 15.56, "45 m", "1 h 48 m"],
 ["Cable clip", 4, "stl/cable_clip.stl", "12.7 x 10.0 x 9.5", 0.46, "5 m", "6 m"],
 ["Cable comb (4 cables)", 1, "stl/cable_comb.stl", "35.0 x 8.0 x 8.0", 1.33, "13 m", "17 m"],
]
def mins(s):
    h = m = 0
    import re
    mh = re.search(r"(\d+)\s*h", s); mm = re.search(r"(\d+)\s*m", s)
    h = int(mh.group(1)) if mh else 0; m = int(mm.group(1)) if mm else 0
    return h*60 + m
def fmt(m): return f"{m//60} h {m%60:02d} m"
tv = tg = tf = ts = 0
for p in pp:
    g = round(p[4]*1.24, 1)
    wp.append([p[0], p[1], p[2], p[3], p[4], g, p[5], p[6]])
    tv += p[4]*p[1]; tg += g*p[1]; tf += mins(p[5])*p[1]; ts += mins(p[6])*p[1]
wp.append(["Total per kid (11 pieces)", 11, "", "", round(tv, 2), round(tg, 1), fmt(tf), fmt(ts)])
for c in wp[wp.max_row]: c.font = Font(bold=True)
wp.append(["Total for 10 kids", 110, "", "", round(tv*10, 1), round(tg*10, 0), fmt(tf*10) + " printer time", fmt(ts*10) + " printer time"])
wp.append([])
for t in ["Estimates from PrusaSlicer 2.9.2: 0.2 mm layers, 2 walls, 15% infill, no supports.",
          "'Fast speeds' assumes about 150 mm/s perimeters and 200 mm/s infill, typical of a fast CoreXY printer like the Centauri Carbon; 'default speeds' are PrusaSlicer's slower defaults. Real times depend on David's slicer profile.",
          "Grams assume PLA at 1.24 g/cm3. Add ~5-10% for purge/brims. Filament is donated by David at first, so it is $0.00 in the per-kid cost.",
          "Test coupons (stl/coupon_case.stl, case corner fit) are for prototyping only, not per kid."]:
    wp.append([t])
for i, w in enumerate([44, 10, 28, 22, 14, 14, 18, 18], 1): wp.column_dimensions[get_column_letter(i)].width = w

wb.save(OUT + "MINI-DECK_Final_Parts_List.xlsx")
with open(OUT + "MINI-DECK_Final_Parts_List.csv", "w", newline="") as f:
    csv.writer(f).writerows(csv_rows)
print(total, total_radio, round(tv,2), round(tg,1), fmt(tf), fmt(ts))
