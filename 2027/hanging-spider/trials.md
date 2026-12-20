## Three bench trials before cutting the old spider

[Bench files](bench/) include STL and STEP in millimetres, two LED maps and an eye test program. All eight solids are fit or test articles. None is approved for overhead use. Prices below are US dollars for separate trials. Reuse tested items and offcuts. Allowances exclude measuring instruments, fixtures already on hand, shipping and labour. No physical tests have been run.

### 1. Will the waist come back square?

Start with a single pair of posts in a captive vertical fixture. Four pairs on a square are needed to measure yaw. The waist has four equal bearing surfaces. Each carbon end bears directly on a glass laminate washer. Only the two small shouldered pilots enter the tube. This keeps printed material out of the primary compression path.

| Quantity for a four-corner mock-up | Source and cost |
| --- | --- |
| Eight 150 mm post stubs and eight 220 mm rails | Four 1 m [25/22 carbon tubes](https://www.easycomposites.us/25mm-22mm-woven-finish-carbon-fiber-tube), two rails plus two stubs per length, $72.15 each. $289 rounded. Use straight 25 mm dummy rods for initial handling only. |
| Four insulating seats, 34 outside, 16.2 bore, 4 thick | [G10/FR4 supplier](https://www.mcmaster.com/products/grade-g-10-fr4-garolite-plates/), $40 allowance for cut parts. Trace the [washer pattern](bench/washer-pattern.step) and machine to measured dimensions. Discard the plastic pattern before loading. |
| Eight [pilot halves](bench/waist-pilot-half.stl) and eight [corners](bench/wet-corner.stl) | Print in the trial materials below. Allow 0.8 kg with waste at $150/kg, $120. |
| Four short adjustable webbing loops with locking buckles, smooth split sleeves, four strap stops, two diagonals per ring, lined saddles, witness tape | $95 allowance from an industrial webbing and fastener supplier. Test loops only. Borrow dial gauges and a force gauge. Use adhesive from the corner trial. |
| Trial materials | About $544 before adhesive. Initial single-pair fit needs only one cut seat, two pilots and two stubs. |

1. Put one pilot into each face of the washer. The 16 mm spigots extend 1.8 mm each into the 4 mm washer, leaving 0.4 mm between them. The 21.5 mm bosses project 12 mm into the nominal 22 mm tubes. A 13 mm hole and two grooves pass water. Keep the halves captive in the fixture. Check for a loose part on every separation. Use a bonded or machined captive insert in any later hardware after validating compatibility. Use a transfer print to verify full annular contact. Reject any seat rocking, chip, closed drain or pilot carrying compression.
2. Make two 260 mm centre squares with the tube ends projecting 1 mm beyond the sleeves. The lower rail centres sit 24 mm below its post ends and the upper ones 24 mm above, giving 52 mm between opposing rails. Fit removable diagonal braces clear of the plates. Check each diagonal against 367.7 mm. Hold the rings captured in the fixture before releasing any keeper.
3. At each corner loop a 15 mm webbing keeper around the two opposing parallel rails, 75 mm inboard from the post. Alternate front and rear pairs to give two on each of those faces. Fit smooth protective saddles and captive stops to keep straps off the socket lips. Buckles face out. Snug by hand without crushing tube walls. This locates the rings for a bench trial. If a seat unloads, uplift now goes into a rail socket in peel. A strap cannot qualify that joint. A separate engineered load path to both frames is still required before lifting.
4. Align the front witness marks. With no pack attached, clip the dead power and data loom away from the rope, join the waist plug and confirm polarity and link continuity. To split, support both rings, isolate, unclip and cap both halves, release all four keepers and lift vertically 15 mm clear of the pilots before moving sideways.
5. Repeat ten dry and ten wet assemblies. Require diagonals within 1 mm of each other, all seats down, no plug strain and less than 1° reassembly error. Apply a measured couple with opposed 10 N pulls 260 mm apart in a guarded fixture. That is 2.6 N·m. A 2° rotation gives 9.1 mm difference between witnesses 260 mm apart. Require less while loaded and under 0.5° residual, in both directions. Repeat after wet cycling. Mark first slip. Do not use the camera to hide mechanical movement.

After engineering review, a restrained fixture can separately screen the seated joint at 157 N then 314 N axial, corresponding to four and two seats in the handling example. Record deflection after a minute and after release. Any powder, cracked seat, loss of full contact, increasing displacement or more than 0.25 mm permanent shortening fails. The 4.55 kN snag case and uplift are **unresolved**. Do not attempt those loads on this jig.

### 2. Wet corner and panel socket

| Trial parts | Source and allowance |
| --- | --- |
| One 200 mm post, two 120 mm rails per trial | Two sets per $72.15 metre of carbon. Use six sets for a first screen, $217 rounded. |
| Six corner bodies and bore ladder | X1C, dried PPA-CF per manufacturer above. Allow 0.65 kg including supports, $98. |
| [3M DP8910NS](https://multimedia.3m.com/mws/media/2522984O/3m-scotch-weld-nylon-bonder-structural-adhesive-dp8910ns.pdf), mixer, compatible dispenser, consumables | $100 allowance with borrowed gun. Nominal 0.2 mm radial bond line. Verify measured gap, required preparation and coverage on sacrificial offcuts. |
| One printed collar, M5 hard sleeve, captive nut and screw, broad washers, backing pad, 100 × 120 fluted PP, rib and foam plug | $20 allowance from a sign shop and industrial fastener supplier. Total $435 before fixture and instrumentation. |

1. Print a [bore ladder](bench/bore-ladder.stl) first. From the notched end its holes are 25.2, 25.4 and 25.6. Measure the tube at four angles and both ends. Gauge the printed holes at room temperature and after conditioning. Select a slip fit with a controlled adhesive gap. Rebuild the CAD to change the hole. Never scale the entire connector or sand away structural carbon to make it fit.
2. The [corner](bench/wet-corner.step) has a 46 mm through sleeve and two 36 mm deep rail seats. Under each socket a 3.5 × 4 mm relief crosses its inner stop so the bore drains. Clock both drains down in use. Compare vertical post bore with one rail bore vertical. Print three per orientation at recorded settings with hardened tooling, full density and support removal access. Inspect layer junctions and roundness. Do not use soluble or trapped supports without checking removal. Reject blocked ports.
3. Slip the [single panel ear](bench/panel-ear.stl) onto a post before closing its ends. On a 200 mm test post put the corner 24 mm and the ear 100 mm from the same end. Index the pad face parallel to one rail and outward from the box. The screw lies 42 mm along the face from the post centre. The pad face sits 40 mm out. The bore is 25.4 mm. The outer slot is 4.5 mm wide and 8.4 high for a nominal 4 mm thick M5 nut, 8 across flats. Gauge the nut first, slide it in flat and close the mouth with a removable keeper. Use the 5.5 mm pilot to align a hard sleeve through the reinforced backing. Confirm the 20 mm screw engages all threads without bottoming and the sheet stays uncrushed. Use the same bonding trial as the corner. This is a single-face sample. The combined collars and the thin rear hatch returns need their own tests.
4. Bond in a square fixture with the intended coating and surface preparation. Follow the current adhesive data and safety sheets, use the specified mixer, vent the work area and record ambient temperature and times. At 23 °C the cited sheet gives about 24 hours to full cure. Keep the drain reliefs clear. Section a spare squeeze-out sample. Reject dry contact, lifted lacquer or unfilled sectors. No adhesion value to this filled print is assumed.
5. Keep one control dry per orientation. Soak the others for 24 hours, drain 10 minutes and weigh. Then alternate eight wet and sixteen dry hours daily for 14 days, including the warmest intended service condition within material limits. Hold a guarded 10 N transverse force 100 mm from the socket mouth, 1 N·m. Measure deflection at 1 minute, 1 hour and daily, always in the same jig. Compare dry to wet controls and remeasure after 24 hours unloaded. Stop for any growing crack, debond, blocked drain or accelerating displacement. Reject more than 0.25 mm residual slip or 0.5° residual rotation. Any continued trend in the last three readings needs a longer test.
6. If a reviewer clears the fixture, screen pullout, torque and bending separately on fresh duplicates. At 100 mm from the mouth, 30.3 N gives 3.03 N·m. Apply 72 N separately normal to the panel seat at its 42 mm offset. Measure collar rotation as well as pad movement. Repeat ten tool insertions and removals through an 85 mm foam well. Use an instrumented guarded setup for any approach to the full 735 N socket shear or 14.7 N·m moment. No loose hanging weights. Stop on first change. Record whether failure is coating, adhesive, tube or print. Never install a test piece.

Six pieces can reject a bad idea early. Replicate any surviving orientation with fresh dry and wet controls before specifying a working limit. A printed bore test cannot qualify the waist or a wind-loaded body.

### 3. One eye on a stand

Use the final 10 mm pitch where possible. For quick hand wiring use the slightly wider option below. All tests start on an isolated, current-limited supply, away from the suspended prop.

| Trial parts | Source and allowance |
| --- | --- |
| 37 RGB emitters | Eight five-packs of [Adafruit 1612](https://www.adafruit.com/product/1612) at the listed $4.95, $39.60. Listing showed unavailable. The text says 8 × 10 and the technical field says 9.1 square. Measure the actual batch. Alternative is the 10 mm PCB with [1379](https://www.adafruit.com/product/1379) emitters and local bypass as in the full build. |
| [Pico](https://www.adafruit.com/product/4864), [74AHCT125](https://www.adafruit.com/product/1787), two momentary switches, resistor, capacitors, protected branch and wire | $4 and $1.50 reference prices, allow $24.50 for the rest. Use equivalent stocked parts after checking pinout. |
| Mask, ring, opal disc, clear 80 mm window or dome, rigid cup, gasket, cable seal and latch samples | $50 prototype allowance. Add $35 for a ground-supported pivot and target marks. |
| NoIR standard, Zero 2 W kit, house Pi 5 kit, accelerator, DI10 on post | $25 + $45 + $85 + $70 + $75 from the full parts list. Allow $30 for bench supplies if needed. About $485 total with the button boards, about $155 for the eye and stand alone. |

1. Lay out a 4, 5, 6, 7, 6, 5, 4 zigzag, starting at upper left **as viewed from the path**. Follow [the 10 mm CSV](bench/pixels-10.csv). A trial [alignment mask](bench/eye-mask-10.stl) has 6.2 mm windows for 5050 packages, with the notch up. For small wired buttons use [10.8 mm mask](bench/eye-mask-10p8.stl) and [matching map](bench/pixels-10p8.csv). That gives 9.35 mm row spacing. The optical span becomes 43.2 mm. Do not claim a final visibility result until repeated at 40 mm travel. Fit insulating backing and strain relief. Mask and [9 mm gap ring](bench/diffuser-gap.stl) are dry jigs. Measure the working gap from emitter face to opal face. Compensate for board recess. Test the front lock between two 90 mm dummy neighbours.
2. Follow the [buffer pin table for 14-pin packages](https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf#page=4) and [pixel power precautions](https://learn.adafruit.com/adafruit-neopixel-uberguide/best-practices). With everything unpowered, wire as below. Keep grounds common and leads short. Power Pico by USB separately. Give the buffer and LEDs the same 5 V branch. Keep 5 V away from Pico GPIO. Start on a 0.30 A current limit with a protected harness. Check supply rise with the reservoir connected and test fault shutdown first.

```text
Dry bench only
5 V limited + ── branch protection ──┬── AHCT125 pin 14
                                     ├── 1000 µF / 10 V (+)
                                     └── pixels +5 V, feed each row
Return ───────┬── Pico GND ───────────── AHCT125 pins 7 and 1
              ├── reservoir (−) ──────── pixel row returns
              └── 0.1 µF ceramic ─────── AHCT125 pin 14

Pico GP0 ── AHCT125 pin 2    pin 3 ── 330 Ω ── DIN 0
DOUT 0 ── DIN 1 ── … ── DOUT 35 ── DIN 36     DOUT 36 open
GP14 ── left momentary ── GND       GP15 ── right momentary ── GND
Unused gates: 4, 10, 13 to +5 V  |  5, 9, 12 to GND  |  6, 8, 11 open

NoIR ── short CSI ── Zero 2 W ))) private LAN ))) Pi 5 + accelerator
                       │     timestamped bearing and confidence back
                       └── local logic link ── Pico ── buffered eye
Separate dry supply ── DI10 on post             no mains on the stand
```

3. Add a 10 kΩ pull-down at pin 2 for startup. Put 330 Ω at the first DIN. Confirm one pixel and colour order. Use [CircuitPython NeoPixel](https://docs.circuitpython.org/projects/neopixel/en/latest/api.html) on the Pico with the matching library and [eye_demo.py](bench/eye_demo.py) as code.py. Neither button gives centre, both turn it dark. This program checks the optics only. It has no detector or charge control. Expect about 153 mA per eye with the proposed pattern. Require under 188 mA steady for the 1.5 A eight-eye budget, no reset, no hot spot and no full-white flash. Stop if it hits the current limit.
4. First call directions manually in random order. For the later automatic trial put the top eye 1.28 m high and the abdomen camera 1.90 m high on the same turntable. Keep the abdomen lens 195 mm farther forward. For the brow trial move the lens to 1.41 m and only 3 mm ahead of the eye plane. Arrange the lamp and walk marks as above. Use the simulation's tracker with measured, timestamped boxes instead of synthetic exposures. Embed the controller only after checking delay. The network detector and hardware bridge are future implementation, not included in the button program.
5. Repeat the earlier night protocol. Require 9/10 correct gaze calls at 5 m, 18/20 correct passes at each advertised distance, no more than one false follow in ten empty minutes, under 350 ms response with 150 ms transport target, no water at seals and no hot enclosure. Include full swing, one person standing still, pairs crossing, loss of WiFi and the fixed path trigger aimed away from the web. Run the quiet period with nobody present. Reject repeat triggers from the spider, log wake delay and count all starts against the 12-wake allowance. Use a dry copy of the wiring for wet tests inside a proven sealed assembly. The bench jig has no rain rating.
