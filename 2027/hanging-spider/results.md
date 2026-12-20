## What the night walk predicts

[Open the standalone simulation](simulation.html). Drag a walker onto the centreline at 5 m, add the skeleton and change the lens position without moving the walker. Then remove the skeleton, park someone at 4 m and raise wind to full. The ring marks the selected person, even while coasting through a missed detection. Numbers are simulation targets and output. There is no night vision measurement here.

The abdomen wins for the approach. For a 1.70 m walker directly behind a 1.75 m opaque skeleton at 2 m, it sees one of four body samples at 5 m and three at 10 m. At the brow both counts are zero. One visible sample could be just a forehead. Conversely, on a 1.12 m child at 1.25 m the brow sees one sample and the abdomen none. Keep the abdomen unless twist or installation height spoils it. With the camera on the house and a clear marker, the view is less obstructed. Its 10 m range starts at the house. The count of visible points alone ignores the range limit.

### A stationary visitor at four metres

The test uses one seeded 60 s run per case after the first second, 10 Hz exposures, 10% base misses, 150 ms delivery, a 200 mm swing either way, ±15° yaw every six seconds and the slider noise model. Errors below compare the estimated horizontal bearing with the current bearing from the eyes, before eye travel saturation. Include the held bearing on a missed frame.

| Camera | Relative twist | Absolute error, 95th percentile | Worst sample |
| --- | ---: | ---: | ---: |
| Brow | 0° or 10° | 6.50° | 11.88° |
| Abdomen | 0° | 6.50° | 11.88° |
| Abdomen | 5° | 11.27° | 16.01° |
| Abdomen | 10° | 16.64° | 21.36° |
| House, visible marker | 0° | 6.76° | 10.74° |

At 4 m even 6.5° is about 46 cm of lateral error. A 5° loose waist pushes it toward 80 cm. Try a stiff registration and low delay before spending money on a higher resolution camera. At 300 ms the 350 ms age limit expires between 10 Hz deliveries. The abdomen keeps a track only 24.64% of the time with this conservative timeout. At 400 ms the controller rejects every packet. A low reported error with poor coverage is no improvement. Budget 150 ms capture to controller and measure it end to end. A frozen feed triggers return even if the last box looked convincing.

### Choosing a person

Pick the most central stable visitor within 5 m before a distant one. Require two consistent observations. Stay with the same bearing and range neighbourhood through brief overlaps. In a 10 s crossing test with two walkers about a metre apart in depth, half wind and 10% misses, the abdomen changes targets once and holds a track for 96.5% of the time. Simply picking the most central detected person on every frame changes 22 times. The comparison uses the same visible candidates, scored against true horizontal offsets for the simple rule. It is a stress case. Two people at the same bearing and depth can still trade places. No identity recognition is needed.

The model provides simulated detections. It does not simulate image formation, IR contrast, glare, an actual recognition model, cloth movement, network congestion or structural safety. The close view uses a centred front rendering with moving diffused patches. The yard uses projected model stations and a point pendulum. The controller takes anonymous bearings and ranges only. IDs are used outside it to score the chosen box. Source is in [model/](model/) as tracker.js, yard.js and walk-ui.js. The build embeds them along with the model and a local WebP face. Running `node model/test-walk.cjs` checks that the tested code is the embedded code. It prints all conditions, including the static zero-error cases.
