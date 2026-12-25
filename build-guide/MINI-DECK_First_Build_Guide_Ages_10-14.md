---
title: "MINI-DECK First Build Guide"
---

# MINI-DECK First Build Guide

**Build your own laptop computer in a tough case, turn it on, and write your first Python program.**

For builders ages 10-14 · Build with an adult helper nearby · Draft for review · Dec 24, 2026

When you finish, the MINI-DECK is yours to keep and take home.

![Diagram 1: the parts of the screen plate, from front to back](img/d1_screen_stack.png)

## 1. Safety first

Read these rules with your adult helper before you start.

1. **Power off first.** Before you touch any cable or wire, unplug the power supply and ask your helper to switch the battery off.
2. **Hold boards by the edges.** The shiny metal parts can be hurt by static electricity, like the shock you get from a doorknob. Touch a metal table leg before you pick up a board.
3. **Be gentle with the battery.** Never open, poke, bend or heat the battery pack. If it looks puffy, cracked or wet, or it gets very hot or smells strange, stop, step back, and tell an adult.
4. **Check every plug before power on.** A cable in the wrong spot can break the screen or the Pi. An adult checks the red display power cable.
5. **Never force a part.** If something won't go in, stop and ask for help. Flat ribbon cables break easily.
6. **Screws: snug, not tight.** Stop turning as soon as the screw holds.
7. **Adults only:** 3D printers, craft knives and cutters. Ask an adult to trim any rough edges on printed parts.
8. **Adult plugs in the wall plug.** Younger builders (ages 10-11) should have an adult right next to them for the cable steps.
9. **Keep drinks away** from the electronics.
10. **Stuck? Ask.** There are no silly questions.

## 2. Tools

| Tool | What it's for | Who uses it |
|---|---|---|
| Small Phillips screwdriver (cross-shaped tip, size M2.5) | Bezel screws, board screws | Builders |
| Soft towel or mat | Protects the screen while you work | Builders |
| Ruler | Checking printed parts | Helper |
| Flush cutters or craft knife | Trimming printed edges | Adult only |
| USB microSD card reader | Putting Raspberry Pi OS on the card | Helper, before the workshop |

## 3. What's in your kit

Put a tick in the box when you find each item.

- ☐ Raspberry Pi 5 board (4 GB): the computer's "brain"
- ☐ 7" Touch Display 2 touchscreen, with a flat ribbon cable, a display power cable and 8 small M2.5 screws
- ☐ microSD card, 128 GB (the storage), with Raspberry Pi OS already put on by your helper
- ☐ Official USB-C power supply (45W), with its cable
- ☐ Official Raspberry Pi keyboard (USB cable attached)
- ☐ SunFounder PiPower 5 battery board (HAT) and battery pack: the battery that powers the Pi 5
- ☐ Starter set: breadboard, jumper wires, red LED, 330 ohm resistor, push button
- ☐ Harbor Freight APACHE 2800 hard case
- ☐ 3D-printed parts: screen tray, screen bezel, 2 keyboard end caps, battery cradle, 4 cable clips, 1 cable comb
- ☐ Optional: Heltec V3 LoRa radio, for sending messages without the internet

**Words to know**

- **HAT:** a small board that sits on top of the Pi. The PiPower 5 HAT is the battery board.
- **GPIO pins:** the two rows of metal pins on the Pi. Wires and HATs plug onto them.
- **Ribbon cable:** a flat cable that carries the picture and touch signals between the screen and the Pi.
- **Breadboard:** a plastic board with holes for building circuits without soldering.

## 4. Where everything goes

![Layout: the base (left) holds the keyboard, battery cradle and storage; the lid (right) holds the screen plate](img/layout_pair.png)

The screen plate goes in the **lid**. The keyboard, battery cradle and storage go in the **base**.

## 5. Assembly

Do the steps in order. Tick the box when each step is done.

### Part A: Get ready

1. ☐ **Check your parts** against the list in section 3. Tell your helper if anything is missing.
2. ☐ **Check the printed parts.** Look for cracks or rough edges. Try the screen in the screen tray: it should drop in easily, without pushing hard.
3. ☐ **Set up your table.** Lay the towel down. Open the case and lay the lid flat.

### Part B: Screen and Pi

4. ☐ **Lay the touchscreen face down** on the towel. On the back, find two connectors: the long ribbon connector and the power connector marked **J1**.
5. ☐ **Plug the ribbon cable into the screen.** Gently lift the small plastic clip on the screen's ribbon connector. Slide in the **wide** end of the ribbon cable, straight. Your helper shows which way the shiny metal side faces. Press the clip closed.
6. ☐ **Put the microSD card into the Pi 5.** The slot is on the bottom of the Pi. Your helper shows which way the label faces. Push gently until it sits snugly.
7. ☐ **Attach the Pi 5 to the back of the screen** with the standoffs (small posts) and screws from the screen box, if your kit uses them. Snug, not tight.
8. ☐ **Plug the ribbon cable into the Pi 5.** Lift the clip on the Pi 5's display connector (next to the HDMI ports). Slide in the **narrow** end, straight, and close the clip.
9. ☐ **Plug the display power cable into J1** on the screen. Leave the other end loose for now.

### Part C: Battery board

10. ☐ **Put the PiPower 5 HAT on the Pi 5.** Line up the HAT's socket with all the GPIO pins, then press down evenly with your thumbs on both ends.
11. ☐ **Plug the battery pack cable into the HAT,** the way your helper shows. If red warning lights come on, unplug it and tell an adult.
12. ☐ **Connect the display power cable to the HAT.** Push its three-hole plug onto the matching pins of the PiPower 5 pass-through header, with the red wire on pin 2 (5V). **An adult checks this.**

![Diagram 2: how power and cables connect](img/d2_connections.png)

### Part D: Screen plate

13. ☐ **Lower the screen tray** over the back of the screen, Pi and HAT. Guide the cables out through the side openings.
14. ☐ **Put the screen bezel on the front,** so the screen shows through the window.
15. ☐ **Screw the bezel to the tray** with the 8 M2.5 screws. Start each screw with your fingers. Then snug them with the screwdriver, going across from one corner to the opposite corner.
16. ☐ **Put the screen plate in the lid,** the way your helper shows. Hold it in place with the case foam or the fasteners your helper prepared.

### Part E: Base

17. ☐ **Slide the two keyboard end caps** onto the ends of the keyboard, until the little lips click over the edge.
18. ☐ **Put the keyboard at the front of the base.** Fix the end caps the way your helper shows (screws into the foam, zip ties, or foam blocks).
19. ☐ **Put the battery pack in the battery cradle.** Run a strap or zip tie through the strap slots if needed. Put the cradle behind the keyboard.
20. ☐ **Plug the keyboard's USB cable into a USB port on the Pi 5.** Use the cable clips or the cable comb to keep cables neat and away from the hinge.
21. ☐ **Put the breadboard, jumper wires, LED, resistor and button** in the storage space behind the keyboard.

### Part F: Final check

22. ☐ **Adult check.** Your helper checks: both ribbon clips closed, red display power cable on the right pins, battery cable plugged in, no loose screws, no squashed cables.
23. ☐ **Close the case slowly.** If something stops it from closing, open it and look. Never force the lid.

## 6. First boot

1. Your helper plugs the power supply into the wall. Then plug the other end into the **USB-C port on the PiPower 5 HAT** (not the Pi). The battery lights show it is charging.
2. If the Pi does not start by itself, press the power button on the PiPower 5.
3. Wait for Raspberry Pi OS to load. The first start can take a few minutes.
4. If a setup screen appears, fill it in with your helper: country, language, time zone, and a username and password you will remember.
5. **Test the touchscreen:** tap the menu and open a window.
6. **Test the keyboard:** open a text editor and type your name.
7. **Test the battery:** unplug the power supply. The deck should keep running. Plug it back in.
8. **Shut down the right way:** click the menu, then Logout, then Shutdown. Wait until the screen goes dark before you unplug anything.

**If something goes wrong**

| Problem | Try this |
|---|---|
| No picture | Is the power supply plugged into the HAT's USB-C port? Check both ends of the ribbon cable and both clips. |
| Picture, but touch doesn't work | Make sure the ribbon cable is pushed all the way in at both ends. |
| Keyboard won't type | Unplug the USB cable and plug it back in. Try a different USB port. |
| Lightning bolt or low-power warning | Use the official 45W power supply and tell your helper. |
| Red battery warning lights | Unplug the battery cable and tell an adult. |

## 7. First project: light up an LED with a button

You will build a small circuit on the breadboard. Then you will write Python code that turns an LED on and off.

### Step 1: Build the circuit (power off)

![Diagram 3: breadboard wiring for the LED and button](img/d3_breadboard.png)

1. ☐ Shut down the deck and unplug the power.
2. ☐ **Ground wire:** connect a jumper wire from a **GND** pin on the GPIO header (on the PiPower 5 pass-through header) to the blue **(-)** rail on the breadboard. This is the "ground" that completes the circuit.
3. ☐ **LED:** push the LED into the breadboard. The **long leg is the + side**.
4. ☐ **LED to Pi:** connect the row with the LED's long leg to **GPIO 17** with a jumper wire.
5. ☐ **Resistor:** connect the **330 ohm resistor** from the row with the LED's short leg to the blue (-) rail. The resistor protects the LED.
6. ☐ **Button:** put the button across the gap in the middle of the breadboard. Connect one side to **GPIO 27** and the other side to the blue (-) rail.
7. ☐ Ask an adult to check your wires. Then turn the power on.

### Step 2: Make the LED blink

1. Open **Thonny**: click the menu, then Programming, then Thonny.
2. Type the code below. Type carefully: capital letters, brackets and spaces all matter.
3. Click **Save** and name it `blink.py`.
4. Click the green **Run** button.

```python
from gpiozero import LED
from time import sleep

led = LED(17)

for i in range(10):
    led.on()
    sleep(0.5)
    led.off()
    sleep(0.5)

print("Done!")
```

**What the code means**

- `from gpiozero import LED` lets Python control an LED.
- `led = LED(17)` tells Python the LED is on GPIO 17.
- `for i in range(10):` repeats the indented lines 10 times.
- `sleep(0.5)` waits half a second.

The LED should blink 10 times.

### Step 3: Control the LED with the button

Make a new file, type this, save it as `button_led.py`, and click Run.

```python
from gpiozero import LED, Button
from signal import pause

led = LED(17)
button = Button(27)

button.when_pressed = led.on
button.when_released = led.off

print("Press the button. To stop, click Stop or press Ctrl+C.")
pause()
```

Hold the button: the LED lights up. Let go: it turns off.

### Challenges

Try these one at a time. Change one thing, run the code, and see what happens.

1. **Faster blink:** in `blink.py`, change `sleep(0.5)` to `sleep(0.1)`. What happens?
2. **More blinks:** change `range(10)` to `range(20)`.
3. **Light switch:** make one press turn the LED on and the next press turn it off. Hint: try `button.when_pressed = led.toggle`.
4. **Counter (harder):** make Python print how many times you press the button.
5. **SOS (harder):** make the LED blink 3 short, 3 long, 3 short.

## 8. Builder checklist

- ☐ I checked all my parts.
- ☐ The screen, Pi and battery board are built, and an adult checked them.
- ☐ The screen plate is screwed together and in the lid.
- ☐ The keyboard, battery cradle and storage are in the base.
- ☐ First boot worked. Touch and keyboard work.
- ☐ The deck runs on battery.
- ☐ My LED blinks, and the button turns it on.
- ☐ I shut down the right way.

**You built a computer! Nice work.**

*The diagrams are simple sketches to help you learn. Always check the real boards and your helper's instructions before you connect anything.*
