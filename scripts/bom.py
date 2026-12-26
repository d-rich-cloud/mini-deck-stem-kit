import os

import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

def m(x): return "$" + format(x, ",.2f")
PS = "https://www.pishop.us/product/"
items = [
 ("Raspberry Pi 5, 4 GB", "Raspberry Pi 5 4GB", "PiShop.us", PS+"raspberry-pi-5-4gb/", 110.00, "In stock"),
 ("Raspberry Pi Touch Display 2, 7\" (includes ribbon cable, GPIO power cable, screws)", "Touch Display 2 (7\")", "PiShop.us", PS+"raspberry-pi-touch-display-2/", 81.95, "In stock"),
 ("Raspberry Pi 27W USB-C power supply, white, US", "Power supply", "PiShop.us", PS+"raspberry-pi-27w-usb-c-power-supply-white-us/", 12.95, "In stock"),
 ("microSD card, 128 GB, Class 10 A1, blank", "microSD", "PiShop.us", PS+"microsd-card-ultra-128gb-class-10-a1-blank/", 26.95, "In stock"),
 ("Official Raspberry Pi keyboard, black/grey, US (cable included)", "Keyboard", "PiShop.us", PS+"official-raspberry-pi-keyboard-black-and-grey-us/", 21.95, "In stock, only 7 listed"),
 ("SunFounder PiPower 5 UPS HAT + battery pack, 5V/5A output (Power Supply option: None)", "Battery (replaces USB-C power bank)", "SunFounder", "https://www.sunfounder.com/products/sunfounder-raspberry-pi-4-ups-power-supply", 34.99, "In stock"),
]
starter = [
 ("Full-size breadboard, 830 points", "PiShop.us", PS+"full-sized-breadboard-830-points/", 6.45, "In stock"),
 ("Male-to-female jumper wires, 40 pcs", "PiShop.us", PS+"male-to-female-jumper-cable-x-40-20cm/", 2.95, "In stock"),
 ("Red 5 mm LED, 1 pc", "PiShop.us", PS+"super-bright-red-5mm-led/", 0.95, "In stock"),
 ("330 ohm resistors, pack of 10 (1 needed)", "PiShop.us", PS+"resistor-330-ohm-16w-5-axial-pack-of-10/", 0.95, "In stock"),
 ("Tactile push buttons, pack of 20 (1 needed)", "PiShop.us", PS+"tactile-button-switch-6mm-20-pack/", 2.55, "In stock"),
]
starter_total = round(sum(s[3] for s in starter), 2)
base = round(sum(i[4] for i in items), 2)
std = round(base + starter_total + 29.99, 2)  # + APACHE 2800 outer case
radio = 18.90
def short(u): return "Heltec page" if "heltec" in u else ("sunfounder.com link" if "sunfounder" in u else ("pishop.us link" if "pishop" in u else u))

d = new_doc("MINI-DECK STEM Program  ·  Parts List & Bill of Materials  ·  Draft for review", landscape=True, margins=(0.6, 0.6, 0.6, 0.6), base=10)
title_block(d, "MINI-DECK · Kids' Cyberdeck STEM Program", "Parts List & Bill of Materials",
            "Per-deck parts, vendor links, prices checked Dec 23, 2026, and cohort totals.",
            "Draft for review · Prices are vendor list prices in USD, before tax and shipping · Stock shown as listed on the vendor page on Dec 23, 2026")

H(d, "1. Standard MINI-DECK: bill of materials per deck", 1)
P(d, "The standard build follows the program deck's MINI-DECK: Raspberry Pi 5 (4 GB), 7\" Touch Display 2, power supply, microSD, cables, keyboard and sensor kit. Updated Dec 23, 2026 per David: the battery is a SunFounder PiPower 5 (5V/5A), the outer case is a bought Harbor Freight APACHE 2800 hard case, and the interior parts are 3D-printed on David's two printers. The sensor kit is priced here as a small **starter sensor set** that fits the deck's ~$15–25 sensor estimate (details in section 2).")
rows = []
for n, line, v, u, p, s in items:
    rows.append([n, line, v, "[[" + short(u) + "|" + u + "]]", m(p), s])
for n, v, u, p, s in starter:
    rows.append([n, "Sensor kit (starter set)", v, "[[" + short(u) + "|" + u + "]]", m(p), s])
rows.append(["Harbor Freight APACHE 2800 weatherproof protective case, Medium, Black (outer case)", "Outer case (bought)", "Harbor Freight", "[[harborfreight.com link|https://www.harborfreight.com/2800-weatherproof-protective-case-medium-black-64551.html]]", "$29.99", "See note"])
rows.append(["3D-printed interior parts: display bezel/mount, Pi and battery trays, keyboard deck plate", "Interior parts (printed)", "David's two printers", "—", "$0.00", "Filament donated by David at first"])
rows.append(["**Standard MINI-DECK total**", "", "", "", "**" + m(std) + "**", ""])
table(d, ["Part", "Program deck line", "Vendor", "Link (checked Dec 23, 2026)", "Price", "Stock"], rows,
      widths=[2.9, 1.5, 1.0, 3.0, 0.8, 1.0], size=8.5, aligns=[None,None,None,None,'r',None])
P(d, "**Case note:** the outer case is a bought **Harbor Freight APACHE 2800**, $29.99 (item 64551, black; the orange version, item 58655, is the same price). Harbor Freight lists interior dimensions of 11-7/8 × 9 × 5-5/16 in. (about 302 × 229 × 135 mm). The page showed no coupon or member price on Dec 23, 2026. The 2800 is the smallest Apache that fits the official keyboard (284.8 × 121.6 mm); the Apache 1800 is about 206 × 143 mm inside, too short for the keyboard. The 7\" Touch Display 2 is about 189 × 120 mm. The case comes with a pick-and-pull foam insert.", size=9.5)
P(d, "**Interior parts:** the display bezel/mount, Pi and battery trays, and keyboard deck plate are 3D-printed on David's own two printers. **David is donating the filament at first, so filament is $0.00 in the per-kid cost.** Rough estimate, not measured: about 150–300 g of filament per deck for all interior parts. At the reference price of $15.95 per 1 kg PLA ([[pishop.us link|" + PS + "pla-1-75mm-filament-black-1kg/]]), that would be roughly $2.40–$4.80 per deck if filament were bought later. The interior parts have not been designed or test-printed yet.", size=9.5)

H(d, "Per-kid cost and cohort totals", 2)
def tot(x, n): return m(round(x*n, 2))
crow = [
 ["Standard MINI-DECK (incl. PiPower 5 and APACHE 2800; printed interior filament $0)", m(std), tot(std,10), tot(std,25)],
 ["Standard + optional Heltec V3 radio ($18.90)", m(std+radio), tot(std+radio,10), tot(std+radio,25)],
]
table(d, ["Configuration", "Per kid", "10 kids", "25 kids"], crow, widths=[5.0, 1.4, 1.6, 1.6], size=9.5, aligns=[None,'r','r','r'])
callout(d, "Headline:", "**" + m(std) + " per kid** for the standard MINI-DECK using priced parts, or **" + m(std+radio) + "** with the optional radio. That's **" + tot(std,10) + " for 10 kids** and **" + tot(std,25) + " for 25 kids** (" + tot(std+radio,10) + " and " + tot(std+radio,25) + " with radios). Filament for the printed interior parts is donated by David at first ($0). Sales tax and shipping are not included.")
P(d, "For comparison, the Nov 2026 program deck estimated ~$270–$380 per kit (~$290–$420 with radio). The Nov 25 grant guide used about $286 per kid. The new figure is a priced build that now includes the bought APACHE 2800 outer case and the PiPower 5 battery.", size=9.5)

page_break(d)
H(d, "2. Sensor options", 1)
P(d, "The starter set (" + m(starter_total) + ") covers the lesson plan's LED and button wiring. The packs below add more sensors for science projects. Packs of 10 or 20 small parts cost less per student when shared across a cohort; the totals here count full packs per student, so they are on the high side.")
srows = [["Starter sensor set (used in the standard build)", "Breadboard, jumper wires, LED, resistor, button", m(starter_total), m(std), tot(std,10), tot(std,25)]]
for name, desc, p, u in [("Waveshare Sensors Pack", "10 sensor modules; no breadboard listed", 49.95, PS+"waveshare-sensors-pack/"),
                         ("PiShop 37-in-1 Sensor Kit V4.0", "37 modules, breadboard, wires; manual not updated for Pi 5 / current OS", 69.95, PS+"sensor-kit-v4-0-for-raspberry-pi/")]:
    t = round(base + p + 29.99, 2)
    srows.append([name + " [[" + short(u) + "|" + u + "]]", desc, m(p), m(t), tot(t,10), tot(t,25)])
table(d, ["Sensor option", "What's included", "Sensor cost", "Deck total", "10 kids", "25 kids"], srows, widths=[2.6, 3.0, 1.0, 1.0, 1.1, 1.1], size=9, aligns=[None,None,'r','r','r','r'])

H(d, "3. Optional radio and alternatives", 1)
alt = [
 ["Heltec WiFi LoRa 32 V3 (\"Heltec V3\"), 915 MHz, no case", "Heltec (maker)", "https://heltec.org/project/wifi-lora-32-v3/", "$18.90", "Listed in stock. Version with shell: $20.90. Choose the 915 MHz band for the US."],
 ["Riitek ultra mini wireless mouse & keyboard", "PiShop.us", PS+"riitek-ultra-mini-wireless-mouse-keyboard/", "$19.95", "63 listed. Compact keyboard alternative, $2.00 less per deck than the official keyboard."],
 ["Rii keyboard and mouse set RK200, US", "PiShop.us", PS+"rii-keyboard-and-mouse-set-rk200-us-92te/", "$24.95", "80 listed. Full-size alternative."],
 ["SanDisk Ultra microSD 32 GB, blank", "PiShop.us", PS+"microsd-card-32-gb-class-10-blank/", "$13.95", "Lower-cost storage; less room for the offline library."],
 ["Official Raspberry Pi microSD 64 GB", "PiShop.us", PS+"raspberry-pi-sd-card-64gb/", "$30.95", "Out of stock."],
 ["Raspberry Pi 5, 2 GB", "PiShop.us", PS+"raspberry-pi-5-2gb/", "$77.50", "Out of stock. The program deck chose 4 GB."],
 ["Raspberry Pi Touch Display (older 7\" model)", "PiShop.us", PS+"official-raspberry-pi-7-touch-screen-display-with-10-finger-capacitive-touch/", "$66.00", "Older model, cheaper than the Touch Display 2 the deck chose."],
]
table(d, ["Part", "Vendor", "Link", "Price", "Stock / notes"], [[a[0], a[1], "[[" + short(a[2]) + "|" + a[2] + "]]", a[3], a[4]] for a in alt],
      widths=[2.9, 1.1, 2.6, 0.8, 2.4], size=8.5, aligns=[None,None,None,'r',None])

H(d, "4. Shared classroom items (not per deck)", 1)
sh = [
 ["USB microSD card reader (for imaging cards)", "PiShop.us", PS+"usb-2-0-keychain-micro-sd-card-reader/", "$2.95", "In stock"],
 ["PLA filament, 1 kg, black (interior parts; donated by David at first, reference price)", "PiShop.us", PS+"pla-1-75mm-filament-black-1kg/", "$15.95", "In stock"],
 ["micro-HDMI to HDMI cable, 3 ft (facilitator display or projector)", "PiShop.us", PS+"micro-hdmi-to-hdmi-cable-for-pi-4-3ft-black/", "$6.45", "In stock"],
 ["Safety glasses, soldering station (only if soldering is offered)", "—", "", "Not verified", "Not priced"],
 ["Spare kits for swaps", "—", "", "Same as a deck", "Suggest 1–2 per cohort"],
]
table(d, ["Item", "Vendor", "Link", "Price", "Stock"], [[a[0], a[1], ("[[" + short(a[2]) + "|" + a[2] + "]]") if a[2] else "—", a[3], a[4]] for a in sh],
      widths=[3.8, 1.0, 3.0, 1.0, 1.2], size=8.5, aligns=[None,None,None,'r',None])

H(d, "5. Things to check before ordering", 1)
for s in [
  "**Battery (power bank swap):** no sealed USB-C power bank with a verified 5V/5A output was found at the Pi vendors checked (PiShop's only power bank is the 3A one, now dropped). The replacement is the **SunFounder PiPower 5**, a UPS HAT with a battery pack rated for **5V/5A output**, made for the Raspberry Pi 5, $34.99 (Power Supply option: None; the US power-supply bundle is $47.99), in stock on Dec 23, 2026. It powers the Pi through the GPIO header, and the Touch Display 2 also draws its power from the GPIO pins.",
  "**PiPower 5 trade-offs (not yet tested with this build):** (1) It is a HAT stacked on the Pi's GPIO pins, and the Pi is mounted on the back of the screen, so the printed mount must leave room for the HAT and its pass-through header. (2) The display's GPIO power cable and the HAT share the GPIO header; the display cable should go on the HAT's pass-through pins, which needs a physical test. (3) SunFounder recommends at least a 32W supply for charging on a Pi 5; the kit's official supply is 27W, so charging may be slow under load. (4) SunFounder's software needs 64-bit Raspberry Pi OS, which the build guide already uses. (5) Students never open the battery pack.",
  "**Keyboard stock:** only 7 official keyboards were listed in stock. For 10 or 25 kids, use an alternative above or confirm stock with the vendor.",
  "**Case and interior fit:** the Apache 2800 fit is checked on paper from published dimensions only. The depth of the lid versus the base is not published. Build and test one prototype deck (case, printed interior parts, PiPower 5 and display) before printing a cohort.",
  "**Apache stock:** Harbor Freight stock at the local store was not checked.",
  "**Tax, shipping and price changes:** not included. The program deck noted prices are volatile because of a memory shortage. Re-check prices before any purchase.",
  "**No purchases have been made.** This list is for planning and funding requests only.",
]:
  B(d, s, size=9.5)
P(d, "Verification: every link above was opened on Dec 23, 2026 and the price was read from the vendor page. Stock is as listed that day.", size=9, color=GREY)
d.save(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'docs', 'MINI-DECK_Parts_List_and_BOM.docx'))
print(base, starter_total, std)
