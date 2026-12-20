## Checks and how to repeat them

These are checks on the model and the pages. Nothing has been built, so none of them is a physical test. Run the commands from this folder.

```bash
python3 -m venv /tmp/spider-env
/tmp/spider-env/bin/pip install build123d scipy trimesh
P=/tmp/spider-env/bin/python

$P model/energy.py          # sight lines, nights per charge
$P model/verify.py          # clearances, mass, cost and loads
$P model/coupons.py         # rewrites the STL, STEP and CSV files in bench/
$P model/check-eye.py       # eye patterns against the LED maps
$P model/make-walk.py       # rewrites simulation.html
node model/test-walk.cjs    # tracking rules, and that the page embeds them
```

To redraw the figures, run `bash model/render-env.sh` once to set up Blender's Python module with `uv`, then `bash model/render.sh lower`. The other view names are upper, yard, profile, twin, lens, left, centre, right, swap and walkface. Add `quick` for a small preview in the temporary folder. Rebuild the simulation after rendering walkface.

The shapes are in form.py, details.py, studio.py and technical.py. Only the assembly volumes and removal paths listed below were checked. Rendered skins omit service cuts where a closed plug follows the surface. Modelled hardware omits threads, production seals, latch details and tolerances.

| Check | Result |
| --- | --- |
| `energy.py` | The 1.10 m point appears at 0.91 m from the rope at the brow and 1.56 m at the abdomen. The default day uses 30.806 Wh. Ten full hours use 55.295 Wh. |
| `verify.py`, crown and fit | Previous tip rise 174 mm. Cup clearance 6 mm, pod to outer ribs 36.5 mm, doors to hood 25.5 mm. Former cheek clearances are historical. |
| `verify.py`, battery path | Two straight pulls past posts, frame, hood, sockets and parked cover. Smallest model gap 4 mm to divider. Tab to throat 13 mm, to hood 2.5 mm. Brow to upper eye 5.84 mm. The e-bike pack sweep is kept for comparison. |
| `verify.py`, totals | Dry 23.02 kg, wet 25.52 kg, USD 3,802. The separate 32 kg screening case gives 627.84 N at twice gravity and 966.3 N combined with the 15 m/s wind example. |
| `test-walk.cjs` | Acquisition, loss, switching, stale data and travel checks passed. Twist at 5° raised the abdomen error from 6.50° to 11.27° at the 95th percentile. |
| `coupons.py`, `check-eye.py` | Eight single-body watertight meshes. The single panel ear cleared virtual post, screw and nut gauges. Six pattern checks lit exactly seven of 37 pixels in software. Mesh closure says nothing about water resistance. |
| Pages in a browser at 390 px | All images load and nothing overflows. The schedule mock moves between 7.2 and 4.9 nights and rejects out-of-order times. The simulation makes no network requests. The controls on the design page change only the estimate. No device is connected. |

Before building, try the dock with dummy packs and measure the post, web and path in the actual yard.
