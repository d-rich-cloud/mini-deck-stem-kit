import os

import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *


import copy as _copy
_list_count = [0]
def N(d, text, size=None, restart=False):
    p = d.add_paragraph(style='List Number')
    rich(p, text, size)
    p.paragraph_format.space_after = Pt(2)
    if restart:
        _list_count[0] += 1
        p._restart = True
    k = _list_count[0]
    if k:
        if k not in d._lists:
            numbering = d.part.numbering_part.element
            baseId = d.styles['List Number'].element.pPr.find(qn('w:numPr')).find(qn('w:numId')).get(qn('w:val'))
            base = [n for n in numbering.findall(qn('w:num')) if n.get(qn('w:numId')) == baseId][0]
            absId = base.find(qn('w:abstractNumId')).get(qn('w:val'))
            abstract = [a for a in numbering.findall(qn('w:abstractNum')) if a.get(qn('w:abstractNumId')) == absId][0]
            aids = [int(a.get(qn('w:abstractNumId'))) for a in numbering.findall(qn('w:abstractNum'))]
            na = _copy.deepcopy(abstract); na.set(qn('w:abstractNumId'), str(max(aids) + 1))
            numbering.insert(0, na)
            newId = max(int(n.get(qn('w:numId'))) for n in numbering.findall(qn('w:num'))) + 1
            numbering.append(parse_xml(f'<w:num {nsdecls("w")} w:numId="{newId}"><w:abstractNumId w:val="{max(aids) + 1}"/></w:num>'))
            d._lists[k] = newId
        p._p.get_or_add_pPr().append(parse_xml(f'<w:numPr {nsdecls("w")}><w:ilvl w:val="0"/><w:numId w:val="{d._lists[k]}"/></w:numPr>'))
    return p

def fix_numbering(d):
    numbering = d.part.numbering_part.element
    style_numpr = d.styles['List Number'].element.pPr.find(qn('w:numPr'))
    baseId = style_numpr.find(qn('w:numId')).get(qn('w:val'))
    base = [n for n in numbering.findall(qn('w:num')) if n.get(qn('w:numId')) == baseId][0]
    absId = base.find(qn('w:abstractNumId')).get(qn('w:val'))
    abstract = [a for a in numbering.findall(qn('w:abstractNum')) if a.get(qn('w:abstractNumId')) == absId][0]
    made = {}
    for p in d.paragraphs:
        if p.style.name != 'List Number':
            continue
        k = getattr(p, '_list_no', 0)
        if k == 0:
            continue
        if k not in made:
            aids = [int(a.get(qn('w:abstractNumId'))) for a in numbering.findall(qn('w:abstractNum'))]
            na = _copy.deepcopy(abstract); na.set(qn('w:abstractNumId'), str(max(aids) + 1))
            numbering.insert(0, na)
            ids = [int(n.get(qn('w:numId'))) for n in numbering.findall(qn('w:num'))]
            newId = max(ids) + 1
            nn = parse_xml(f'<w:num {nsdecls("w")} w:numId="{newId}"><w:abstractNumId w:val="{max(aids) + 1}"/></w:num>')
            numbering.append(nn)
            made[k] = newId
        p._p.get_or_add_pPr().append(parse_xml(f'<w:numPr {nsdecls("w")}><w:ilvl w:val="0"/><w:numId w:val="{made[k]}"/></w:numPr>'))

d = new_doc("MINI-DECK STEM Program  ·  Kid's Build Guide  ·  Draft for review", base=11)
d._lists = {}
title_block(d, "MINI-DECK · Kids' Cyberdeck STEM Program", "MINI-DECK Build Guide",
            "Build your own computer, set it up, fix problems, and try your first projects.",
            "For builders ages 10–14, with an adult helper · Draft for review · Dec 23, 2026")

callout(d, "Hi, builder!", "You are about to build a real computer. It's called a **MINI-DECK**. It has a touchscreen, a keyboard, and a battery pack so it can work away from the wall. When it's done, it's **yours to keep and take home**.")

H(d, "Safety rules", 1)
for s in ["**Power off first.** Unplug the power before you touch any cable or wire.",
          "**Hold boards by the edges.** The tiny metal parts can be damaged by static or bent.",
          "**Never open the battery pack.** If it looks puffy, cracked or gets very hot, stop and tell an adult.",
          "**Soldering is optional and only with an adult.** You don't need soldering to build your MINI-DECK.",
          "**Ask an adult** if something doesn't fit. Never force a part."]:
  B(d, s)

H(d, "What's in your kit", 1)
checkbox_lines(d, [
  "Raspberry Pi 5 board (4 GB): the \"brain\"",
  "7\" Touch Display 2 touchscreen, with its flat ribbon cable, GPIO power cable and small screws",
  "microSD card with Raspberry Pi OS already on it (your storage)",
  "Official USB-C power supply (27W)",
  "Keyboard",
  "SunFounder PiPower 5 battery board (HAT) and its battery pack",
  "Starter sensor set: breadboard, jumper wires, LED, resistor, push button",
  "Harbor Freight APACHE 2800 hard case (outer case)",
  "3D-printed interior parts: display bezel/mount, Pi tray, battery tray, keyboard deck plate",
  "Optional: Heltec V3 LoRa radio for mesh texting",
  "Small Phillips screwdriver (shared)"], size=10.5)

H(d, "Part A · Assemble your MINI-DECK", 1)
steps = [
 ("Check your parts", "Lay everything out. Tick each item on the kit list above. Tell an adult if anything is missing."),
 ("Get the screen ready", "Place the touchscreen face down on a soft, clean surface, like a folded towel. Find the two connectors on the back: one for the flat ribbon cable and one marked **J1** for the power cable."),
 ("Connect the ribbon cable to the screen", "Find the flat ribbon cable. For a Raspberry Pi 5, use the cable with a smaller end (22 pins) and a larger end (15 pins). Gently lift the plastic clip on the screen's connector. Slide the **larger** end in straight, metal strips facing the right way as shown by your facilitator. Press the clip closed. Don't force it."),
 ("Connect the ribbon cable to the Pi", "Lift the clip on the Pi 5's display connector (marked **DISP** or next to the HDMI ports). Slide the **smaller** end in straight and close the clip."),
 ("Connect the screen's power cable", "Plug the small end of the GPIO power cable into **J1** on the screen. Leave the three-pin end loose for now. You will connect it to the PiPower 5 in a later step. An adult checks this: a wrong connection can damage the screen."),
 ("Insert the microSD card", "Slide the microSD card into the slot on the underside of the Pi (do this before the PiPower 5 and bezel go on), label facing the way your facilitator shows. It should click or sit snugly."),
 ("Add the PiPower 5 battery board", "With the power off, line up the PiPower 5 HAT with the Pi's GPIO pins and press it down evenly onto its standoffs, as your facilitator shows. It is the deck's battery, and it gives the Pi 5 the 5V/5A it needs."),
 ("Connect the screen's power cable to the HAT", "The screen also gets power from the GPIO pins. Plug the three-pin end of the screen's power cable onto the matching pins on the PiPower 5's pass-through header: **red wire to pin 2**. An adult checks this."),
 ("Mount the screen in the printed bezel", "Fit the screen and Pi, with the PiPower 5 on top, into the 3D-printed display bezel/mount. Make sure the ports and the PiPower 5's USB-C charging port are still easy to reach."),
 ("Fit the bezel into the case lid", "Open the APACHE 2800 case. Place the display bezel into the **lid** and secure it the way your facilitator shows. The screen should face out when the lid is open."),
 ("Mount the battery pack", "Put the PiPower 5 battery pack into the 3D-printed battery tray in the **base** of the case. Connect its cable to the PiPower 5 board, leaving enough slack so the lid can open and close without pulling the cable. Never open the battery pack."),
 ("Mount the keyboard", "Set the keyboard into the 3D-printed keyboard deck plate in the base, next to the battery tray. Plug the keyboard's USB cable into one of the Pi's USB ports, with enough slack for the lid to open."),
 ("Final check before power", "With an adult, check: ribbon cable clips closed at both ends, red wire on pin 2, screws snug, microSD card in, nothing loose."),
]
for i, (t, s) in enumerate(steps, 1):
    p = d.add_paragraph(); rich(p, f"**Step A{i} · {t}.** {s}")
    p.paragraph_format.space_after = Pt(4)
P(d, "Assembly steps follow the official Raspberry Pi Touch Display 2 instructions: [[raspberrypi.com/documentation/accessories/touch-display-2.html|https://www.raspberrypi.com/documentation/accessories/touch-display-2.html]]. Your facilitator's demo comes first.", size=9.5, color=GREY)

H(d, "Assembly checklist", 2)
checkbox_lines(d, ["Ribbon cable fully in and clips closed at both ends", "PiPower 5 HAT seated on the Pi", "Screen power cable on the HAT, red wire on pin 2", "Screen in the printed bezel, bezel in the lid", "Battery pack in its tray, cable connected with slack", "Keyboard in the deck plate, plugged in", "Lid opens and closes without pinching cables", "microSD card inserted", "Adult checked the cables"], size=10.5)

page_break(d)
H(d, "Part B · Software setup", 1)
H(d, "B1. Prepare the microSD card (adults, before the session)", 2)
for s in ["On a computer, install **Raspberry Pi Imager** from [[raspberrypi.com/software|https://www.raspberrypi.com/software/]].",
          "Put the microSD card in a card reader.",
          "In Imager, choose **Raspberry Pi 5**, then **Raspberry Pi OS (64-bit)** with the desktop, then the card. Write it.",
          "Optional: in Imager's settings, set a hostname like minideck-07. Do **not** save home Wi-Fi passwords on cards that go home with students.",
          "Label each card and keep one spare."]:
  N(d, s, restart=(s == "On a computer, install **Raspberry Pi Imager** from [[raspberrypi.com/software|https://www.raspberrypi.com/software/]]."))

H(d, "B2. First boot (students, with a facilitator)", 2)
for s in ["Check that the microSD card is in.",
          "Plug the power supply into the **PiPower 5's USB-C port**. **An adult plugs the other end into the wall.** Then press the PiPower 5 power button once to turn it on.",
          "Wait. The first start can take a few minutes and may restart once.",
          "Follow the setup screens: country, language and time zone.",
          "Create your username and a **password you can remember but others can't guess**. A few random words together works well.",
          "Skip Wi-Fi for now if you're at school. You'll set up home Wi-Fi at home with a parent or guardian.",
          "Let updates install if asked and if internet is available.",
          "When you see the desktop, you're in! 🎉"]:
  N(d, s, restart=(s == "Check that the microSD card is in."))

H(d, "B3. Find your way around the desktop", 2)
for s in ["The **menu** (top-left) opens your programs, like Thonny for Python and Scratch.",
          "The **file manager** shows your files and folders.",
          "Tap the screen or use the keyboard to move around. The touchscreen works like a tablet.",
          "**Always shut down from the menu** before you unplug. Pulling the plug can damage your files."]:
  B(d, s)

H(d, "B4. Power on the go", 2)
P(d, "Shut down from the menu, then unplug the wall power supply from the PiPower 5. Press the PiPower 5 power button once to run the deck from its battery. The battery lights show how much charge is left. To turn the battery off, shut down the deck first.")

H(d, "B5. Optional: mesh radio", 2)
P(d, "If your kit has a Heltec V3 radio, an adult flashes it with Meshtastic firmware before the session ([[meshtastic.org|https://meshtastic.org/docs/getting-started/flashing-firmware/esp32/]]). Attach the antenna **before** turning it on. Set it up from a phone app or a web browser as your facilitator shows, using a first name or nickname only. Then send a message to another deck with no internet and no cell service.")

page_break(d)
H(d, "Part C · Troubleshooting", 1)
P(d, "**Fix-it rule:** change one thing at a time, then test again. Write down what you tried in your builder's log.")
table(d, ["Problem", "Try this"], [
  ["Nothing happens when I plug in power", "Is the power supply plugged into the wall and the PiPower 5? Did you press the PiPower 5 power button? Check the small light on the Pi board. Ask an adult to try a known-good power supply."],
  ["Screen stays black", "Shut down and unplug. Check the ribbon cable at both ends: straight, fully in, clips closed. Check the screen power cable in J1 and on the GPIO pins. Restart."],
  ["Screen is on but touch doesn't work", "Check the ribbon cable seating. Restart. If it still doesn't work, tell a facilitator."],
  ["Picture shows but is upside down or sideways", "Tell a facilitator. The screen orientation can be changed in the screen settings."],
  ["Won't start: no desktop, or colored screen", "Make sure the microSD card is pushed in all the way. Try the spare imaged card."],
  ["Keyboard doesn't type", "Unplug it and plug it into a different USB port. Check that its cable is firmly connected."],
  ["Lightning-bolt icon or low-power warning", "The power source is too weak. Use the official 27W power supply plugged into the PiPower 5, and tell a facilitator."],
  ["Deck won't run on battery", "Check that the battery pack cable is plugged into the PiPower 5, and press the PiPower 5 power button once. Check the battery lights; if they are off, charge it."],
  ["Battery won't charge", "Make sure the power supply is plugged into the PiPower 5's USB-C port, not the Pi. Tell a facilitator."],
  ["Wi-Fi won't connect at home", "Check the Wi-Fi name and password with a parent or guardian. Move closer to the router. Restart the deck."],
  ["LED or button project doesn't work", "Power off. Check each jumper wire against the diagram. Make sure the LED is the right way round (long leg to the resistor side). Check the resistor is in place."],
  ["Python says \"SyntaxError\" or \"NameError\"", "Look at the line number in the message. Check spelling, capital letters, quotes and brackets. Names must match exactly."],
  ["Deck is slow or frozen", "Wait a minute. If it's still frozen, hold the power button to turn it off, then start again. Tell a facilitator if it keeps happening."],
], widths=[2.2, 4.7], size=10)
callout(d, "Asking for help:", "Say **what you were doing**, **what happened**, and **what you already tried**. That's how real IT people report problems.")

page_break(d)
H(d, "Part D · First projects", 1)
H(d, "Project 1 · Python: talk to your computer", 2)
P(d, "Open **Thonny** from the menu. Type this into a new file, save it as hello.py, and press **Run**.")
code(d, ["name = input(\"What is your name? \")", "print(\"Hello, \" + name + \"! Welcome to your MINI-DECK.\")"])
P(d, "**Try this:** make it ask a second question. Add a loop that prints a countdown from 5.")
code(d, ["for number in range(5, 0, -1):", "    print(number)", "print(\"Liftoff!\")"])
P(d, "**Challenge: quiz game.** Ask three questions, check the answers, and keep score.")
code(d, ["score = 0", "answer = input(\"What part of the MINI-DECK stores your files? \")", "if answer.lower() == \"microsd card\":", "    score = score + 1", "    print(\"Correct!\")", "else:", "    print(\"It's the microSD card.\")", "print(\"Score:\", score)"])
P(d, "Prefer blocks to typing? **Scratch** is in the menu too.")

H(d, "Project 2 · Make an LED blink and a button work", 2)
P(d, "**Power off before wiring.**")
for s in ["Put the LED in the breadboard. The longer leg is the positive (+) side.",
          "Connect the resistor from the LED's long-leg row to a jumper wire.",
          "Connect that jumper wire to **GPIO 17**. Connect the LED's short leg to a **GND** pin.",
          "For the button: connect one side to **GPIO 2** and the other side to **GND**.",
          "Have an adult check your wiring, then power on."]:
  N(d, s, restart=(s == "Put the LED in the breadboard. The longer leg is the positive (+) side."))
P(d, "Your facilitator will show the pin positions on a GPIO diagram. In Thonny, run:")
code(d, ["from gpiozero import LED, Button", "from signal import pause", "", "led = LED(17)", "button = Button(2)", "", "button.when_pressed = led.on", "button.when_released = led.off", "pause()"])
P(d, "**Try this:** make the LED blink instead with led.blink(). Add a second LED on another pin.")
P(d, "Note: the 37-in-1 sensor kit's printed manual and examples were written for older Raspberry Pi OS versions. The hardware works, but use gpiozero examples like the one above.", size=9.5, color=GREY)

H(d, "Project 3 · Basic networking", 2)
P(d, "Open the **Terminal** from the menu and try these commands:")
code(d, ["hostname          # your deck's name", "hostname -I       # your deck's address on the network", "ping -c 3 raspberrypi.com   # is the internet reachable?"])
for s in ["**Network:** computers connected so they can share information.",
          "**IP address:** a computer's address on the network, like a house address for mail.",
          "**Router:** the box that connects your home network to the internet.",
          "**Wi-Fi:** a network you join without a cable."]:
  B(d, s)
P(d, "**Mesh challenge (optional radio):** line up three decks with radios. Send a message from the first to the third. What happens if the middle deck is turned off or moved behind a hill? Meshes pass messages along from radio to radio, and trees, hills and buildings can shorten the range.")
P(d, "**Offline challenge:** \"The internet went away. What still works?\" Open the offline library (**Kiwix**, [[kiwix.org|https://www.kiwix.org/en/]]) and find the answer to a question you choose, like \"How do volcanoes form?\" Your facilitator copies the library files to your deck from a USB drive.")

H(d, "Project 4 · Cyber hygiene: be a cyber defender", 2)
for s in ["**Make a strong passphrase.** Pick four random words and join them, like otter-lamp-rocket-snow. Longer is stronger. Never use your name or birthday.",
          "**Keep passwords private.** Don't share them with friends, and don't write them where others can see.",
          "**Update your deck.** Install updates when asked. Updates fix security problems.",
          "**Be careful with downloads and links.** Only install programs from places your parent, guardian or teacher trusts.",
          "**Protect personal info.** Don't post your address, school, phone number or passwords online.",
          "**Lock it up.** Shut down or lock your deck when you walk away."]:
  N(d, s, restart=(s == "**Make a strong passphrase.** Pick four random words and join them, like otter-lamp-rocket-snow. Longer is stronger. Never use your name or birthday."))
P(d, "**Mission:** make a \"Cyber Defender\" card with your top three rules and tape it near where you use your deck at home.")

H(d, "Take-home quick start", 1)
checkbox_lines(d, ["Charge the battery before your first trip: plug the power supply into the PiPower 5 until all four battery lights are on.", "Set up home Wi-Fi with a parent or guardian.", "Shut down from the menu before unplugging.", "Keep the deck dry and away from heat.", "Stuck? Use the troubleshooting table, then ask a parent or guardian. The program presenter supports setup after you take your deck home."], size=10.5)
d.save(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'docs', 'MINI-DECK_Build_Guide.docx'))
print('ok')
