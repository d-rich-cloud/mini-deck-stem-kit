import os

import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

d = new_doc("MINI-DECK STEM Program  ·  Workshop & Lesson Plan  ·  Draft for review")
title_block(d, "MINI-DECK · Kids' Cyberdeck STEM Program", "Workshop & Lesson Plan",
            "Eight sessions in which every student builds a MINI-DECK laptop, learns to use it, and takes it home.",
            "Draft for review · Prepared Dec 23, 2026 · Free to kids and schools · Funded by grants and business sponsors · First test site: a charter school in Michigan's Upper Peninsula")

H(d, "1. Program at a glance", 1)
table(d, ["Item", "Plan"], [
  ["What kids build", "A MINI-DECK: a portable Raspberry Pi 5 (4 GB) computer with a 7\" Touch Display 2 touchscreen, keyboard, a SunFounder PiPower 5 battery (5V/5A), a starter sensor set, and a Harbor Freight APACHE 2800 hard case with 3D-printed interior parts. Optional LoRa mesh radio (Heltec V3)."],
  ["Who it's for", "Ages 10–14 (about grades 5–8), the age range chosen on Dec 24, 2026. Younger kids can join with a helper; older kids get the stretch challenges."],
  ["Group size", "Plan for 1 adult per 4–5 students. A teacher stays present, as the program deck asks."],
  ["Length", "8 sessions of about 60–75 minutes (for example, once or twice a week after school), plus an optional showcase. A one-day workshop version is in section 6."],
  ["Build flow", "Follows the program deck's five steps: **assemble → wire sensors → install OS → code → take it home**."],
  ["Ownership", "Each student keeps the MINI-DECK and takes it home. A parent/guardian permission form is collected first (program deck)."],
  ["Cost", "See the Parts List & Bill of Materials. $0 to the school and to families."],
], widths=[1.5, 5.4], size=10)

H(d, "Learning goals", 2)
P(d, "By the end of the program, each student can:")
for g in [
  "**Name the main parts of a computer** (processor board, storage, screen, keyboard, power) and explain what each one does.",
  "**Assemble a working computer safely**, including the touchscreen's ribbon cable and power cable, and check their own work with a checklist.",
  "**Use a Linux desktop**: open programs, manage files, connect to Wi-Fi at home, and shut down properly.",
  "**Write and change simple Python programs**, including programs that read a button or sensor and control an LED.",
  "**Explain basic networking**: what a network, IP address and Wi-Fi are, and how a mesh passes messages from one radio to the next.",
  "**Practice cyber hygiene**: strong passwords, updates, safe downloads, and knowing what personal information not to share.",
  "**Solve problems with a checklist** instead of guessing, and ask for help with a clear description of what happened.",
  "**Explain resilience**: \"The internet went away. What still works?\" using the offline library.",
]:
  B(d, g)

H(d, "Career pathways", 2)
P(d, "IT · cybersecurity · engineering · emergency communications (from the program deck and capabilities one-pager).")

H(d, "2. Safety rules (read before Session 1)", 1)
H(d, "General", 2)
for s in [
  "Low-voltage only. Students use only the kit's USB power supply and the PiPower 5 battery pack.",
  "Power is disconnected before any cable, ribbon or jumper wire is moved. Only an adult plugs the power supply into a wall outlet.",
  "Handle boards by the edges. Keep drinks and food away from the tables.",
  "A teacher or adult is present for every session.",
]:
  B(d, s)
H(d, "Batteries (PiPower 5 battery pack)", 2)
for s in [
  "The PiPower 5 battery pack is a sealed lithium battery. Students never open, puncture, bend or take apart a battery pack.",
  "Adults check each battery pack before handing it out. Do not use one that is swollen, cracked, leaking, very hot, or smells odd. Set it aside and tell the lead adult.",
  "Charge the battery only through the PiPower 5 with the kit's power supply, on a hard surface, where an adult can see them. Don't leave them charging unattended or overnight in the classroom.",
  "Keep battery packs away from heat, and don't store them in a hot car or in direct sun.",
  "Send the manufacturer's safety notes home with the deck.",
]:
  B(d, s)
H(d, "Soldering (optional)", 2)
for s in [
  "Soldering is optional and adult-supervised only (program deck). The standard build uses no soldering: sensors connect with jumper wires or come on modules.",
  "If a session includes soldering, it is done by students only with an adult at the soldering station, one or two students at a time. Everyone at the station wears safety glasses.",
  "Soldering irons are hot (well above the temperature that burns skin). Irons always go back in their stands, and the station is switched off and checked at the end.",
  "Solder can give off fumes. Use the station in a well-ventilated room, or with fume extraction if the school has it. Wash hands afterward.",
  "Never touch the tip or a joint that was just soldered. Let parts cool before picking them up.",
]:
  B(d, s)
H(d, "Radio (optional LoRa mesh)", 2)
B(d, "Attach the radio's antenna before turning the radio on. Use only the license-free 915 MHz band in the US. Messages on a shared mesh can be read by others, so students use first names or nicknames only.")
H(d, "Privacy and network", 2)
B(d, "No student data is collected by the program, and the decks never connect to the school network (program deck). Home Wi-Fi setup is done at home with a parent or guardian.")

H(d, "3. Before the first session (facilitator checklist)", 1)
checkbox_lines(d, [
  "School approval and a room with tables and power outlets are confirmed; a teacher will be present.",
  "Parent/guardian permission forms are collected for every student.",
  "All kits are counted and checked against the Parts List. One or two spare kits are on hand for swaps.",
  "microSD cards are pre-loaded with Raspberry Pi OS using Raspberry Pi Imager (see the Build Guide, Part B). Keep one spare imaged card.",
  "APACHE 2800 cases are on hand, one per student plus spares, and the interior parts (display bezel/mount, Pi and battery trays, keyboard deck plate) are printed ahead of time on David's two printers.",
  "The offline library (Kiwix) is downloaded once and copied to a USB drive for Session 6.",
  "Optional radio: Meshtastic firmware is flashed onto each Heltec V3 ahead of time by an adult, if the cohort includes radios.",
  "Safety glasses are at the soldering station if soldering will be offered.",
  "Name labels or stickers are ready so each student can mark their own kit.",
])

H(d, "4. Session-by-session plan", 1)
P(d, "Each session follows the same rhythm: **Warm-up (5–10 min) → Teach (10 min) → Build or do (30–45 min) → Check & share (10 min)**. Times are guides and can flex with the group.")

sessions = [
 dict(t="Session 1 · Meet Your Computer", goals=["Name the main parts of a computer and what each does.", "Handle boards safely and follow the power-off rule.", "Start a builder's log (a notebook or sheet where students record what they did and what went wrong)."],
  mats=["1 MINI-DECK parts kit per student (Pi 5 board, Touch Display 2, power supply, microSD card, keyboard, PiPower 5 battery, sensor set, APACHE 2800 case and printed interior parts), kept powered off", "Builder's log per student", "Parts name cards or a labeled parts poster", "Optional: the GRID-DECK demo lab, if the assembly demo was scheduled"],
  flow=[("Warm-up", "\"What's inside a laptop?\" Students guess the parts; list them on the board."),
        ("Teach", "Show each MINI-DECK part and name it: brain (Pi board), memory card (storage), screen, keyboard, power. Safety rules: edges only, power off before touching cables."),
        ("Do", "Parts scavenger hunt: students match parts to name cards and find the GPIO pins, USB ports, USB-C power port and microSD slot. Each student labels their kit with their name."),
        ("Check & share", "Each pair explains one part to the group. Start the builder's log.")],
  assess="Parts-matching check (section 5, item A1)."),
 dict(t="Session 2 · Assemble the Deck", goals=["Connect the Touch Display 2 to the Pi 5 with the ribbon cable and GPIO power cable.", "Mount the Pi and PiPower 5 on the display, then fit the deck into the APACHE 2800 case with the printed interior mounts.", "Use a checklist to confirm the build before power is connected."],
  mats=["Each student's kit from Session 1", "Small Phillips screwdriver (the display includes its M2.5 screws)", "Assembly checklist (Build Guide, Part A)", "Adult helper for cable checks"],
  flow=[("Warm-up", "Review the power-off rule and how to hold a ribbon cable by its ends."),
        ("Teach", "Demonstrate the ribbon cable: lift the clip, slide the cable in straight, press the clip closed. Show the GPIO power cable position (red wire to pin 2)."),
        ("Do", "Students follow Build Guide steps A1–A11 in pairs, checking each other's cables. An adult checks every cable before any power is connected."),
        ("Check & share", "Each student ticks the assembly checklist and notes one thing that was tricky in the builder's log.")],
  assess="Assembly checklist complete and adult sign-off (A2)."),
 dict(t="Session 3 · First Boot and the Linux Desktop", goals=["Insert the microSD card and power on safely.", "Use the desktop: open apps, find files, use the touchscreen and keyboard.", "Shut down properly before unplugging."],
  mats=["Assembled decks", "Pre-imaged microSD cards", "27W USB-C power supplies (adults plug into outlets; plugged into the PiPower 5)", "Keyboards"],
  flow=[("Warm-up", "\"What happens when you press the power button?\" Predict, then watch."),
        ("Teach", "Show how to insert the microSD card, connect power, and do the first-boot setup screens. Stress: shut down from the menu before unplugging."),
        ("Do", "Students boot, complete setup with a facilitator (choose a password they can remember but others can't guess), explore the desktop, open a file manager, and practice a proper shutdown and restart."),
        ("Check & share", "Quick quiz: why not just pull the plug? Students write the answer in their log.")],
  assess="Boot check: deck starts to the desktop and shuts down cleanly (A3)."),
 dict(t="Session 4 · Wire Sensors (no soldering)", goals=["Understand inputs (button, sensor) and outputs (LED).", "Build a simple circuit on a breadboard with jumper wires.", "Run a first sensor program that an adult or the guide provides."],
  mats=["Starter sensor set per student: breadboard, jumper wires, LED, resistor, push button", "Assembled decks (powered off while wiring)", "Wiring diagrams from the Build Guide, Project 2"],
  flow=[("Warm-up", "Input or output? Show a button, a light, a temperature sensor; students sort them."),
        ("Teach", "GPIO pins, and why an LED needs a resistor. Show a wiring diagram and how to read it."),
        ("Do", "Students wire an LED and a button with jumper wires, power off. An adult checks the wiring, then students power on and run the ready-made blink and button programs."),
        ("Optional", "Soldering station for older or interested students, adult-supervised only, with safety glasses."),
        ("Check & share", "Students show their circuit and explain which part is the input and which is the output.")],
  assess="Circuit works (LED lights, button changes it) and student explanation (A4)."),
 dict(t="Session 5 · Code in Python", goals=["Open Thonny and run a Python program.", "Change a program (messages, numbers, loops) and predict what will change.", "Write a short program of their own, such as a name badge, a counter or a quiz."],
  mats=["Decks with keyboard", "Project 1 handout (Build Guide)", "Optional: Scratch, which is also listed in the program deck"],
  flow=[("Warm-up", "Give the computer instructions in plain English: \"make a sandwich\" as exact steps. That's a program."),
        ("Teach", "print(), variables, input(), a loop. Live-code a two-line program."),
        ("Do", "Students type and run the Project 1 programs, then change them. Stretch: combine Python with the Session 4 LED."),
        ("Check & share", "Code swap: partners run each other's program and describe what it does.")],
  assess="Python task: runs without errors and includes one change the student made (A5)."),
 dict(t="Session 6 · Networks, Wi-Fi and the Offline Library", goals=["Explain what a network is and what Wi-Fi does.", "Find the deck's network information.", "Use the offline library and explain why it matters when the internet is down."],
  mats=["Decks", "USB drive with the Kiwix offline library files", "Optional LoRa radios (Heltec V3) pre-flashed with Meshtastic", "Simple network diagram poster"],
  flow=[("Warm-up", "\"How does a message get from one computer to another?\" Draw students' ideas."),
        ("Teach", "Network, router, Wi-Fi, IP address, in kid terms. Then: \"The internet went away. What still works?\""),
        ("Do", "Students copy the offline library from the USB drive and search it. Run hostname -I or check the Wi-Fi icon to see network status. Optional radio: send a text between two radios and pass it along a line of radios to show a mesh."),
        ("Check & share", "Students list three things their deck can still do with no internet.")],
  assess="Networking questions and offline-library task (A6)."),
 dict(t="Session 7 · Cyber Hygiene and Troubleshooting", goals=["Create and judge strong passwords.", "Know what personal information to keep private online.", "Follow update and safe-download habits.", "Use the troubleshooting checklist."],
  mats=["Decks", "Password strength cards (long phrases vs. short words)", "Troubleshooting checklist (Build Guide, Part C)", "A \"broken\" demo deck set up by an adult (for example, keyboard unplugged)"],
  flow=[("Warm-up", "Which password is stronger, and why? Vote on pairs of examples (made-up ones only)."),
        ("Teach", "Five cyber hygiene habits: strong unique passwords, don't share passwords, keep software updated, be careful with downloads and links, keep personal info private."),
        ("Do", "Students make a passphrase rule card to take home. Then fix-it stations: adults set up common problems and students use the checklist to find and fix them."),
        ("Check & share", "Each group reports the problem they fixed and which checklist step found it.")],
  assess="Cyber hygiene quiz and fix-it station (A7)."),
 dict(t="Session 8 · Make It Yours and Take It Home", goals=["Finish and personalize the deck.", "Complete a small project to show.", "Prepare to use the deck at home, including home Wi-Fi with a parent or guardian."],
  mats=["Decks in their APACHE cases", "Stickers or labels for personalizing the case lid", "Take-home sheet: quick start, safety notes, troubleshooting checklist", "Showcase sign-up (optional)"],
  flow=[("Warm-up", "Students pick the project they are proudest of."),
        ("Do", "Final checks with the take-home checklist. Personalize the case lid. Finish a small project (a Python program, a sensor gadget, or an offline-library scavenger hunt)."),
        ("Share", "Mini showcase: each student shows their deck and one project for 30–60 seconds."),
        ("Take it home", "Students receive the take-home sheet. Remind them that home Wi-Fi is set up with a parent or guardian, and that the presenter supports setup after they take their decks home.")],
  assess="Final build check, project demo and student reflection (A8). Post-survey."),
]
for s in sessions:
    H(d, s["t"], 2)
    P(d, "**Learning goals**", keep=True, after=1)
    for g in s["goals"]: B(d, g)
    P(d, "**Materials (per student unless noted)**", keep=True, after=1)
    for m in s["mats"]: B(d, m)
    table(d, ["Part", "What happens"], s["flow"], widths=[1.1, 5.8], size=9.5)
    P(d, "**Check for learning:** " + s["assess"])

H(d, "Optional showcase", 2)
P(d, "The program deck offers sponsors a thank-you logo at the showcase or a name on the case. A showcase can be a short family event where students demo their decks, the offline library and (if used) the mesh radios. Get school and family permission before taking or sharing any photos of students.")

page_break(d)
H(d, "5. Assessment", 1)
P(d, "Assessment is low-stakes and based on what students build, explain and fix. Give a short pre-survey in Session 1 and the same questions as a post-survey in Session 8 to see what changed.")
H(d, "Build and skills checklist", 2)
table(d, ["#", "Session", "Student can…", "Not yet", "Almost", "Got it"], [
  ["A1", "1", "Name at least 4 computer parts and what each does", "☐", "☐", "☐"],
  ["A2", "2", "Assemble the deck; cables seated and checked by an adult", "☐", "☐", "☐"],
  ["A3", "3", "Boot to the desktop and shut down properly", "☐", "☐", "☐"],
  ["A4", "4", "Wire an LED and button; explain input vs. output", "☐", "☐", "☐"],
  ["A5", "5", "Run a Python program and make one working change", "☐", "☐", "☐"],
  ["A6", "6", "Explain a network and find something in the offline library", "☐", "☐", "☐"],
  ["A7", "7", "Pick the stronger password and fix one problem with the checklist", "☐", "☐", "☐"],
  ["A8", "8", "Show a working deck and explain one project", "☐", "☐", "☐"],
], widths=[0.4, 0.65, 3.75, 0.7, 0.7, 0.7], size=9.5)

H(d, "Pre/post survey (read aloud for younger students)", 2)
for q in ["I can name the parts inside a computer.", "I could put a computer together with help.", "I have written code before.", "I know what to do if the internet stops working.", "I know how to make a strong password.", "I know what personal information to keep private online.", "I am interested in a job in computers, technology or engineering."]:
  B(d, q + "   — Not yet / A little / Yes")
P(d, "Short answer: \"What is one thing your MINI-DECK can do when the internet is down?\"")

H(d, "Program impact measures (for grants and sponsors)", 2)
P(d, "These are counts and survey results the program collects itself. No results exist yet; record them per cohort.")
for m in ["Number of students who started and who finished.", "Number of working decks taken home.", "Sessions attended per student.", "Pre/post survey change on the questions above.", "Number of students who complete the final project demo.", "Family showcase attendance, if a showcase is held.", "Follow-up (optional, with permission): are students still using the deck a few months later?"]:
  B(d, m)

page_break(d)
H(d, "6. One-day workshop version (about 5–6 hours, or two half-days)", 1)
P(d, "For a school visit, a camp day, or a first pilot. Students still build and take home their MINI-DECK. To fit one day, adults pre-image the microSD cards, pre-print the interior parts, and pre-flash any radios. Sensors and the mesh radio become short demos instead of full lessons.")
table(d, ["Time", "Block", "What students do", "Materials"], [
  ["0:00–0:30", "Welcome & parts", "Safety rules, parts scavenger hunt, label kits", "Kits (powered off), name labels"],
  ["0:30–1:30", "Assemble", "Build Guide A1–A6 in pairs; adult cable check", "Kits, screwdrivers, assembly checklist"],
  ["1:30–1:45", "Break", "", ""],
  ["1:45–2:30", "First boot", "Insert card, boot, desktop tour, proper shutdown", "Imaged microSD cards, power supplies, keyboards"],
  ["2:30–3:15", "Lunch", "", ""],
  ["3:15–4:00", "Code", "Python Project 1 in Thonny; change the program", "Decks, Project 1 handout"],
  ["4:00–4:40", "Sensors", "Wire an LED and button; run the blink program", "Starter sensor sets"],
  ["4:40–5:15", "Offline & safe", "Offline library search; \"What still works?\"; password game", "USB drive with Kiwix files, password cards"],
  ["5:15–5:45", "Show & take home", "Quick demo, personalize case lid, take-home sheet", "Take-home sheets, stickers"],
], widths=[0.9, 1.2, 2.9, 1.9], size=9.5)
P(d, "**One-day check:** deck boots, student runs and changes one program, and student names one offline use. Use the same pre/post survey, shortened to 3 questions if time is tight.")

H(d, "7. Links to the rest of the kit", 1)
for m in ["**MINI-DECK Build Guide**: step-by-step assembly, software setup, troubleshooting and first projects.",
          "**Parts List & Bill of Materials**: parts, vendor links, prices checked Dec 23, 2026, and cohort totals.",
          "**Two-Page Pitch**: for grants and business sponsors."]:
  B(d, m)
P(d, "Prepared for David W. Rich, retired USAF Master Sergeant. Draft: nothing in this kit has been sent to any school, funder or sponsor.", size=9, color=GREY)
d.save(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'docs', 'MINI-DECK_Workshop_and_Lesson_Plan.docx'))
print("ok")
