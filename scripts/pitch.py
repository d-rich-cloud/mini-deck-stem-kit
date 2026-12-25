
import sys; sys.path.insert(0, '/workspace/cyberdeck-stem-kit/src')
from lib import *

d = new_doc("MINI-DECK · Kids' Cyberdeck STEM Program  ·  Draft for review", margins=(0.7, 0.7, 0.55, 0.5), base=10)
title_block(d, "MINI-DECK · Kids' Cyberdeck STEM Program", "Help a Kid Build a Computer to Keep",
            "A free, hands-on STEM program for underserved charter and tribal schools. Students build their own MINI-DECK laptop and take it home.",
            "Draft for review · Dec 23, 2026 · Contact: David W. Rich · [email / phone]")

H(d, "The problem", 2)
P(d, "Underserved charter and tribal schools, including rural schools in Michigan's Upper Peninsula, often have limited access to hands-on computing and electronics. Many students only use computers as sealed boxes. Few get to open one, build one, or take one home to keep learning.")

H(d, "The program", 2)
P(d, "Each student builds a **MINI-DECK**: a portable Raspberry Pi 5 computer with a 7\" touchscreen, keyboard, a 5V/5A battery (PiPower 5), sensors, and a rugged Harbor Freight APACHE 2800 hard case with 3D-printed interior parts, with an optional mesh radio for texting without internet or cell service. It follows five steps: **assemble, wire sensors, install the OS, code, take it home**.")
cols = d.add_table(rows=1, cols=2)
L, R = cols.cell(0,0), cols.cell(0,1)
def fill(cell, items):
    first = True
    for it in items:
        p = cell.paragraphs[0] if first else cell.add_paragraph()
        first = False
        rich(p, "•  " + it, 9.5); p.paragraph_format.space_after = Pt(1)
fill(L, ["**Free** to kids and schools; funded by grants and business sponsors.",
         "**Kids keep it.** The deck is theirs for homework, research, coding in Python or Scratch, and science projects.",
         "**Starts small:** a 45–60 minute GRID-DECK assembly demo at $0 to the school, then workshops, then a full program."])
fill(R, ["**Safe by design:** low-voltage only; soldering optional and adult-supervised only; parent/guardian permission form; decks never connect to the school network.",
         "**Works offline:** an offline library, plus optional license-free 915 MHz mesh text.",
         "**First test site:** a charter school in Michigan's Upper Peninsula."])
for c in (L, R): c.width = Inches(3.55)
d.add_paragraph().paragraph_format.space_after = Pt(0)

H(d, "What students learn", 2)
P(d, "Building and troubleshooting a real computer · Linux desktop skills · Python coding · sensors and circuits · basic networking and mesh radio · cyber hygiene · resilience (\"The internet went away. What still works?\"). Career pathways: IT, cybersecurity, engineering and emergency communications.", size=9.5)

H(d, "Cost per kid", 2)
table(d, ["Configuration", "Per kid", "10 kids", "25 kids"], [
 ["Standard MINI-DECK", "$332.63", "$3,326.30", "$8,315.75"],
 ["With optional Heltec V3 mesh radio", "$351.53", "$3,515.30", "$8,788.25"],
], widths=[3.6, 1.2, 1.2, 1.2], size=9.5, aligns=[None,'r','r','r'])
P(d, "Includes the PiPower 5 battery and the APACHE 2800 case. Prices checked on vendor pages Dec 23, 2026, before tax and shipping. Interior parts are 3D-printed by the program; filament is donated for now. Full parts list available on request.", size=8.5, color=GREY)

page_break(d)
H(d, "Impact we will track", 2)
P(d, "The program is new, so there are no results yet. Each cohort will report:", size=9.5)
table(d, ["Measure", "How it's collected"], [
 ["Students started and finished; decks taken home", "Attendance and take-home checklist"],
 ["Change in skills and confidence", "Same short survey before Session 1 and after Session 8"],
 ["Build and coding skills", "Session checklists: working build, Python change, fix-it task"],
 ["Final projects shown", "Count of students completing the Session 8 demo"],
 ["Continued use at home (optional, with permission)", "Family follow-up a few months later"],
], widths=[3.4, 3.7], size=9)

H(d, "Ways to sponsor", 2)
table(d, ["Tier", "What it funds", "Amount"], [
 ["**Kit Sponsor**", "One student's MINI-DECK to build and keep", "$______"],
 ["**Cohort Sponsor**", "MINI-DECKs for a cohort of 10 or 25 students", "$______"],
 ["**Workshop Sponsor**", "A workshop or one-day session at a school, including materials", "$______"],
 ["**Program Partner**", "Help grow from workshops into a full program across more schools", "$______"],
 ["**In-Kind Donor**", "Parts, filament, tools or space", "In-kind"],
], widths=[1.6, 4.2, 1.3], size=9.5)
P(d, "Sponsor thank-you: a logo at the student showcase, or a name on the case (from the program proposal). [Confirm recognition options.]", size=9)

H(d, "Grants", 2)
P(d, "The program also applies to STEM education grants. Several funders require a nonprofit or fiscal sponsor. Current leads and deadlines are kept in the program's grant list.", size=9.5)

callout(d, "Next step:", "Approve a school visit for the free assembly demo, and support the take-home kit program, contingent on funding. **[Contact details]**")
P(d, "David W. Rich · Retired USAF Master Sergeant · [Sugar Island / Upper Peninsula, MI]", size=9.5, bold=True)
d.save('/workspace/cyberdeck-stem-kit/MINI-DECK_Two_Page_Pitch.docx')
print('ok')
