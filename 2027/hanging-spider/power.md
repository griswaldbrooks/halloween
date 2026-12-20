## A week between charges

Use **two Greenworks 24 V, 8 Ah packs**. They sit side by side behind the rear hatch. The nominal duty cycle below gives 7.18 nights. A busy path will shorten that. This is energy between charges. Bring both packs inside on wet or freezing nights.

By the owner's account these packs can power other equipment. The [Greenworks manual](https://www.greenworkstools.com/cdn/shop/files/GW_24V_Battery_Manual.pdf) requires dry, frost-free storage, and that limit stands. The dock itself is untested. Start with dummy cartridges and current-limited supplies, then check the output each bay uses and that a pack wakes after a long idle spell. Never bypass the battery electronics.

### The daily clock

Use local time. [Sunset in Weymouth is 5:47 pm on October 25 and 5:39 pm on Halloween 2027](https://sunrisealmanac.com/us/massachusetts/weymouth/2027/october/). Set the following starting times on the phone. Keep the schedule on the spider through network and daylight-saving changes.

| Default | What runs | Pair energy per day |
| --- | --- | ---: |
| 1 am to 3 pm, off | Only status, clock and pack protection. No camera, detector, eyes, sound or lamp. Reject live requests in this interval. | 14 × .14 = 1.96 Wh |
| 3 to 5:30 pm and 10:30 pm to 1 am, quiet watch | Fixed sensor watches the path. Camera normally off. A crossing gives a short silent wake. | 5 × .14 + .20 + 1.279 = 2.18 Wh |
| 5:30 to 10:30 pm, full show | Run the camera, blink between groups and light the eyes on approach. Allow sound during active visits. | 5 × .14 + 5 × 4.3625 / .84 = 26.67 Wh |

Use a separate [Optex FTN-ST](https://optexamerica.com/products/intrusion-detection/ftn-st) dual passive infrared detector on a fixed post beside the approach. Its 2 or 5 m narrow zone crosses the path upstream, facing away from the moving web. Power this sensor and its relay bridge at the house or post. Send a local authenticated wake event. Give a brief blink immediately, bring up video for at most a minute, require two person detections for gaze and shut it down cleanly. Mask foliage and the road, reject chatter for 30 seconds after each wake and count false events. The camera may boot too late for a fast walker. If the link fails, the full show still starts by clock and runs locally. Quiet watch stays asleep without a valid trigger.

I allow an extra .04 W for listening in watch and twelve one-minute wakes shared across both periods, each at show average plus .02 Wh boot overhead. Verify boot energy and time in the yard. Total 30.81 Wh/day or 215.64 Wh/week from 221.18 usable. That leaves just 5.54 Wh for error. With 20 such wakes per day the week slips to 6.99 nights. Ten full hours would take 55.30 Wh/day or four nights. With twelve wakes the mean regulated show load must stay below **4.49 W**, about 26.8% active, before viewing. If busy, shorten the full slot or swap one pack. Time changes in the mock update the calculation locally.

### Where the energy goes

For comparison the tables below isolate the five-hour full show without quiet wakes. The 25% busy fraction is an assumption. Add 1.48 Wh/day for the proposed quiet watch. Round 3 ran the computer and sound continuously. The 55.5 Wh LiPo, 75% use and 88% conversion gave 55.5 × .75 × .88 / 18.6 = 1.97 hours. The computer took more than half. Keep the lamp on its own supply. Move inference to the house, stream from a [Pi Zero 2 W](https://www.raspberrypi.com/products/raspberry-pi-zero-2-w/) at the window, and use local motion tracking if the network fails. Put the video processor and lights to sleep between shows. A full reboot on every approach would miss visitors.

| Estimated watts on the spider | Empty walk | Following someone | Round 3 |
| --- | ---: | ---: | ---: |
| Camera, encoder and radio | 2.00 | 2.60 | 10 including detector |
| Eight eyes | 0.20 | 6.10 | 6.10 |
| Eye controller and local bus | 0.30 | 0.50 | 0.50 |
| Sound and amplifier | 0.05 | 0.60 | 2.00 |
| Regulated total | 2.55 | 9.80 | 18.60 |

Empty eyes give a faint red blink for about a tenth of the time. Switch off the pixel supply and hold data low between blinks. Leaving 296 pixels powered and sending black alone could cost 1.48 W. Mute the amplifier between short calls. Measure start surges and limit audio duty. The house takes about another 5.5 to 8.5 W for detection and 10 W at the lamp, about 81 Wh per show at this duty, before mains losses. Moving watts off the line saves suspended mass. It does not save those watts at the outlet.

- Two 21.6 V × 8 Ah packs store 345.6 Wh. The [US product](https://www.greenworkstools.com/collections/24v-powerall/products/24v-8-0ah-battery-with-bi-directional-usb-c-port) says 172.8 Wh each. The manual gives 21.6 V nominal and 24 V maximum for LBHPTC8 and LBMXTC8. At 85% usable and 40 Wh per night a warm pair gives 7.34 nights. Another 20% cold loss gives 5.88.
- For the new estimate I reserve 20% of nameplate for age, shutdown and imbalance and reduce what remains by another 20% for cold. Both are assumptions. Available energy is 221.18 Wh. The daily limit is **31.60 Wh at the packs**. Allow 0.10 W continuously for the status server, timer and monitoring plus 0.02 W per tool pack for internal and interface drain. That is 3.36 Wh per day including 2.66 Wh outside show hours. These are targets to measure, including WiFi reconnects.
- At 84% net efficiency the show can average (31.60 − 3.36) × .84 / 5 = **4.74 W** at the loads. At 25% busy, 2.55 + .25 × 7.25 = 4.36 W. Each day takes 5 × 4.3625 / .84 + 3.36 = 29.33 Wh. The week takes 205.29 Wh. At 30% it takes 220.40 Wh. With the other 19 hours fully off the break-even point is 30.26% before viewing. At 100% expect 3.59 evenings. An extra continuous 0.10 W consumes another 16.8 Wh a week, more than the 25% case's margin.
- Log each branch with a watt-hour meter, including two cold mornings and seven 19-hour gaps. Test an empty walk, a busy walk, radio loss and a pack change. Verify the camera and pack temperatures stay within ratings. Require seven scheduled starts, no manual button press, a usable image and no more than 221 Wh total including viewing. Record energy to the first protective stop and revise the reserve from the weaker pack. Do not force a restart after low voltage.

### What the packs buy

All columns use the same cold and capacity factors. Each number means five-hour evenings including standby. Read each group as **one / two / three** packs. Use actual Wh on an unfamiliar label. For n tool packs with total energy E, divide .64 E by 5 × load / .84 + 24 × (.10 + .02 n). Use .80 conversion and .05 W each for the higher voltage e-bike cases. The comparison changes only the show load, keeping the new timer and server. Fractions are energy estimates. Round down for complete nights.

| Pack reference | Wh each | kg each | New USD each | Round 3 load | Reduced load |
| --- | ---: | ---: | ---: | ---: | ---: |
| Greenworks 24 V max 8 Ah | 172.8 | 0.99 | 130 | 0.97 / 1.94 / 2.90 | 3.83 / 7.54 / 11.13 |
| Milwaukee M18 XC4.0 | 72 | 0.70 | 139 | 0.41 / 0.81 / 1.21 | 1.60 / 3.14 / 4.64 |
| DeWalt DCB205 example, 18 V nominal | 90 | 0.70 | 169 | 0.51 / 1.01 / 1.51 | 2.00 / 3.93 / 5.80 |
| Grin 36 V 14.5 Ah | 522 | 3.15 | 400 | 2.79 / 5.52 / 8.20 | 10.82 / 20.84 / 30.13 |
| Grin 48 V 21 Ah, rounded down per seller | 1,000 | 5.00 | 600 | 5.34 / 10.57 / 15.71 | 20.74 / 39.92 / 57.72 |

Four 72 Wh packs still give only 6.09 evenings. Four 90 Wh packs give 7.61. Count packs already in hand at zero purchase cost. Three or four are capacity comparisons. A second two-place plate would need another hatch or a second row behind a swing-out tray, new restraints and a fresh mass check. Do not stack the second row in the rope passage. Change spares while standing behind the hanging spider. The single dock budget does not include another plate.

### A removable two-pack dock

[Dock with rear cartridge out](figures/twin.png). The [Canadian Greenworks reference](https://greenworkstools.ca/collections/site-wide/products/24v-8-0ah-high-power-battery-with-type-c-usb) gives 2.18 lb and sides of 3.25, 3.05 and 5.51 inches. Check the actual casing, rail and latch. Use two 84 × 84 × 142 mm trial volumes, side by side behind the rear hatch. Centres 88 mm toward the hatch and 310 mm above the plate underside, 48 mm either side of the centreline. Two 22 × 262 × 12 crosspieces on insulated saddles carry the backplate, hood and two 92 × 174 replaceable shoes with bolt spacing 72 × 156. Each shoe carries the correct captive receiver and its electrical protection. Use a 144 × 208 mm sloping roof with a downturned 17 mm rear drip and two 4 mm splash walls just outside the bay edges. Route runoff around both seals. Keep a positive stop under each pack, a thumb release and a separate captive retaining band. Pull the entire cartridge horizontally. Allow for connector release travel within the carrier. The vendor slide need not face the opening. The model checks the pull envelope, not the tool contacts. Add a sealed door per slot behind the splash hood, sealed interconnects, moisture witnesses and a tether on the outer hatch. Keep the other bay closed.

| Evidence | What I would trust |
| --- | --- |
| Greenworks manual pp. 4, 9 and 10 | Built-in over-discharge protection, balancing and short protection. Discharge −10 to 50 °C, storage 0 to 45 °C and charging 4 to 40 °C. The listed 8 Ah variants offer USB PD. In the dock test, load the chosen output and check that it wakes after 19 hours. A [24 V slide adapter](https://www.akkuhalter.de/en/adapter-for-greenworks-24v-batteries-black-pla.html) only lists 2 and 4 Ah variants. Check the rail fit on the actual 8 Ah pack. |
| [Milwaukee XC4.0](https://www.milwaukeetool.com/48-11-1840) and [retailer](https://www.homedepot.com/p/203630473) | REDLINK specifies discharge protection and cell monitoring in the tool system and operation below −18 °C. It does not establish independent interruption at exposed terminals. Treat it as tool-dependent. Check the exact charger and indoor temperature limits. |
| [DeWalt tool manual](https://www.dewalt.com/GLOBALBOM/QU/DCF961B/1/Instruction_Manual/EN/NA410912_DCF961_DCF964_T1_NA.pdf#page=10) and [DCB205 listing](https://www.acmetools.com/dewalt-20-volt-max-50-amp-hours-lithium-power-tool-battery-dcb205/885911362801.html) | The tool shuts off on deep discharge. Give no credit to a bare adapter. The charger section warns against charging below 4.5 °C. Use the actual pack's limits for discharge. [MilWalt](https://partsbuilt.com/battery-adapter-with-low-voltage-protection-milwaukee-dewalt-compatible-milwalt/) lists a $24.95 protected adapter for M18 and DeWalt. Verify thresholds and compatibility. No outdoor rating assumed on any of these docks. |

Each removable plate has two independent branches. Pack output → DC fuse close to source → monitored low-voltage, thermal and overcurrent disconnect → controlled inrush → reverse blocking → common input bus. A [TI LM74700-Q1](https://www.ti.com/product/LM74700-Q1) plus its external MOSFET illustrates ideal-diode isolation. It needs a separate disconnect. Use a keyed connector per family, a separate matching input stage per voltage and a regulator rated down to the lowest allowed input. A USB source needs a proper negotiated sink per bay, a loss-of-contract shutdown and source-side state monitoring. Regulated USB voltage cannot tell cell voltage. Verify the pack cutoff and stop early on measured capacity. For a raw output require documented cell protection and a latched cutoff set above the maker's limit under load. Never defeat a handshake. Do not directly parallel packs or mix families. The higher branch can carry everything. Size and test either for the whole peak current.

Only release a bay after the other proves healthy under full demand. Open the departing branch electronically before separating contacts. Verify no reverse current or eye reset with unequal bench sources, one removed, reinsertion, an open fuse and a shorted isolation device under current limit. Inhibit release on a fault. Select fuses from wire limits, inrush and available DC fault current. If the output sleeps during the dock test, use a different output. A dummy load to keep a pack awake wastes the week's margin. Use original chargers indoors, dry and attended. Treat the seven nights as **charge life**, separate from permission to leave a pack outside.

### Why the e-bike pack lost the back hatch

[Grin 48 V](https://ebikes.ca/ebike-parts/battery-stuff/batteries/48v-21ah-downtube-battery.html) lists 365 × 100 × 124 mm, a 50 A management board and UL 2271 certification. Check the label and listing on the delivered model. [Grin 36 V](https://ebikes.ca/ebike-parts/battery-stuff/batteries/b3615-li-dt.html) is 365 × 100 × 105 mm with a 40 A board. I found no equivalent certification on that page and no numerical water rating on either. The [downtube manual](https://ebikes.ca/amfile/file/download/file/210/product/707/) specifies upright mounting and warns about water, standby drain and charging cold. A vehicle battery listing does not qualify a hanging installation.

[Keyed rail and housing](figures/swap.png). The original cheek case was only 200 mm tall. The lower frame gives about 385 mm clear between the rails, before the speakers, hood or release stroke. The abdomen was the only credible fit. This earlier envelope study is ruled out by the rear-hatch requirement. It is shown for comparison only. Sit the long pack upright 74 mm to the right of the rope and 6 toward the yard. Bottom 710 above the foot plate, then 365 pack and an assumed 60 lift before pulling out. A separate sealed lid under the roof, rail, bottom seat, two retained bands and an independent catch are needed. The flattest wall gap is only 3 mm. Check the key, charge cap, hand clearance, line swing and real cradle before building. The key carries no overhead load. A second would need a mirrored rail and a new left brace. Three would require moving outside the central bay. The extra packs are a poor trade.

Use only the matched cradle, a DC-rated fuse immediately at its takeoff, disconnect and precharge, then independent 5 V branches. [Mean Well RSD-30G-5](https://www.meanwell.com/Upload/PDF/RSD-30/RSD-30-spec.pdf) takes 18 to 72 V and gives 5 V, 6 A. Allow two 113 × 60 × 25 mm, 0.25 kg units in separate dry housings, one near camera and one near face, within the carrier and power budgets. Verify heat, output protection and inrush at 42 or 54.6 V maximum. Check Grin's 54.4 V pack field against its 54.6 V charger option before use. Allow $100 for the matched ST3 charger. Use the exact supplier-approved combination through the charge port only, at room temperature, supervised away from combustibles and exits. Follow [CPSC charging guidance](https://www.cpsc.gov/node/65775). The actual management drain and minimum holding current are unknown. Test seven low-load cycles and the timer before promising automatic wake.

A pack and rail add 6.35 kg for 48 V. At 2g this adds 125 N at the waist and 9.2 N·m from the offset, about 35 N transfer across 260 mm. Two tool cartridges with dock add 3.23 kg, 63 N and about 5.6 N·m at the lower box. Their gravity load bypasses the waist. The last column counts upper battery loads only. Rebalance after weighing. These figures assume the load reaches structural posts, never a panel.

| Carried configuration | Wet kg | Static N | Twice gravity N | Resultant N with 15 m/s example | Extra waist N at 2g |
| --- | ---: | ---: | ---: | ---: | ---: |
| Greenworks pair | 25.52 | 250 | 501 | 889 | 0 |
| Milwaukee pair | 24.94 | 245 | 489 | 883 | 0 |
| Grin 36, one | 26.79 | 263 | 526 | 903 | 88 |
| Grin 48, one | 28.64 | 281 | 562 | 925 | 125 |
| Grin 48, two | 34.99 | 343 | 687 | 1,005 | 249 |
| Grin 48, three | 41.34 | 406 | 811 | 1,094 | 374 |

### B. A smaller pack and solar

Keep the panel and battery on the ground, well clear of the web and tree. [Weymouth late October](https://weatherspark.com/m/26895/10/Average-Weather-in-October-in-Weymouth-Massachusetts-United-States) averages 2.8 kWh/m² a day on the ground at month's end. That already includes ordinary clouds. A [Renogy flexible 100 W](https://www.renogy.com/products/100-watt-12-volt-flexible-monocrystalline-solar-panel) costs about $150, weighs 2.4 kg and spans 1,093 × 582 mm. Face it south on a secured unshaded support or roof with open sky around midday. Take no credit for tilt. At 65% net yield allow 182 Wh/day. At an assumed quarter of that under branches allow 45.5. Even a 50 W panel gives only 91 in an open spot. Partial shade can do worse.

Use a [LiTime 12 V 50 Ah TM Smart](https://www.litime.com/products/12v-50ah-tm-lifepo4-battery-with-bluetooth), $216, 5.11 kg, 640 Wh. With a [Victron SmartSolar 75/10](https://www.victronenergy.com/media/pg/Manual_SmartSolar_MPPT_75-10_up_to_100-20/en/technical-specifications.html) allow 6.5 Wh/day for its 20 mA draw and sensing. Panel nominal Voc 24.4 V and Isc 5.16 A. Check cold Voc, start headroom and fusing. Protect terminals indoors or in a suitable dry enclosure. Set the battery maker's profile, no equalisation. Fit [battery temperature sensing](https://www.victronenergy.com/media/pg/Manual_SmartSolar_MPPT_75-10_up_to_100-20/en/configuration-and-settings.html) with charge inhibit below 5 °C and retain the independent pack cutoff. No charging on lost sensing.

For an autonomous comparison this supply also powers the detector. At 30% busy allow 8.25 W idle, 17.6 active, 1.5 cable allowance, 88% conversion, plus 2.4 Wh controls and 6.5 Wh solar overhead. Total 80.24 Wh/day. Break-even sun is 44% of open yield. At 15% yield for three grey days the 410 Wh usable store falls to 251 Wh. Three days of zero charge leave 169. Seven zero days fail. At full activity allow 117.4 Wh/day. Log the actual site in October. Allow $150 for controller and sensing, $180 for support and protection. About 8 kg fixed before mounting. Allow 23.1 kg wet on the line including a cable tail and local detector. I would skip solar in the trees.

### Ground fallback

If the wet-weather limits rule out an event, the fallback is a sheltered [LiTime 24 V 50 Ah TM Smart](https://www.litime.com/products/litime-24v-50ah-tm-bluetooth-lifepo4-battery), 1,280 Wh, $308, 9.59 kg, matched [10 A LFP channel](https://www.litime.com/products/24v-10a-and-12v-10a-2-bank-battery-charger) about $196. Keep the detector beside it, use separate fused cable support clear of the moving rope, and check snag loads. At 9.75 W idle and 18.7 W active, 30% duty over five hours, 0.4 W cable, 88% conversion and 0.10 W controls, allow 527 Wh per week before watch against 819 usable. The lamp stays independently powered. Allow 22.65 kg wet with the free cable. [LiFePO4 has greater thermal stability](https://www.energy.gov/sites/default/files/2024-05/EED_2827_FIG_SafetyStrategy%20240505v2.pdf#page=12) than common metal-oxide chemistries. Protect the terminals and charge dry under supervision within the maker's temperature limits.
