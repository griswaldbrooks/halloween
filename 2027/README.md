# Halloween 2027

## Hanging spider

The yard's hanging spider, redesigned as a reusable prop: the same lumpy red and yellow body, rebuilt as eight removable foam faces on two carbon tube boxes, with eight LED eyes that follow people walking past. It is a paper design finished in December 2026. Nothing has been bought, printed or tested.

Everything is in [hanging-spider/](hanging-spider/):

| File | What it is |
| --- | --- |
| [index.html](hanging-spider/index.html) | The design on one page, with photos and drawings. Start here. |
| [simulation.html](hanging-spider/simulation.html) | The night walk: drag people around the yard and see what the camera sees |
| [report.md](hanging-spider/report.md) | The engineering report, with a list of its sections |
| [bench/](hanging-spider/bench/) | Print files, LED maps and the eye test program for the [three bench trials](hanging-spider/trials.md) |
| [model/](hanging-spider/model/) | Scripts that rebuild the figures, the simulation and the bench parts ([how](hanging-spider/evidence.md)) |

### Opening the page

The images are in Git LFS. Run `git lfs pull` after cloning, then open `2027/hanging-spider/index.html` in a browser from your own copy. GitHub shows only its source. Both pages work offline.

### Decided

- The camera is in the abdomen, 1.90 m up, so it can see over people and the skeletons.
- Two Greenworks 24 V, 8 Ah packs sit in the cephalothorax behind a hatch on its back. Each swaps in under ten minutes with the spider hanging.
- The spider comes down only to replace an upper leg or at the end of the season.
- The eyes move by LED only.
- A status page with a live view runs on the home WiFi.
- The show is off from 1 am to 3 pm.
- Radar was rejected.

### Still open

- The new frame, its joints, and the knot and foot are untested. By the owner's account the existing metal ropes, nylon lines, pulley and trees have held a heavier spider for several years, including through a nor'easter.
- The battery dock needs a test with dummy packs first. Greenworks requires dry, frost-free storage, so the packs come indoors on wet or freezing nights.
- The seven nights per charge, the 25.5 kg wet weight and the $3,802 cost are estimates.
- Nobody has checked yet whether the camera picks out people in the dark, or whether visitors can read the gaze.
- The waist has to come back square after it is taken apart, or the eyes aim off to one side.

The [plan](hanging-spider/plan.md) ranks the open questions and gives a build order from January to October 2027.
