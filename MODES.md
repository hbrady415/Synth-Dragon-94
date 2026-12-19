# Synth-Dragon for VS Code: the modes

A set of visual modes for VS Code, from a quiet neon grid to a full lightning storm.
Previews of each are in `previews/`. Measurements below were taken on an Apple M4
Mac; other machines will differ.

## How it works

- `synth-dragon.py` copies CSS from the files in this folder into VS Code's own
  `workbench.html` as one inline `<style>` block. Nothing else in VS Code changes.
- VS Code's Content-Security-Policy stays intact. The script checks it after every
  write and restores the file if anything is off.
- Only local CSS is injected: no JavaScript, no URLs, no fonts or images from the
  internet. The script refuses CSS containing `url(`, `@import`, `<`, and similar.
- The original `workbench.html` is backed up in `backup/` before the first change.
  `remove` puts it back byte for byte.
- VS Code shows an "installation appears to be corrupt" notice after a change.
  That is expected: choose "Don't show again".

## Commands

Run in Terminal (not VS Code's own terminal, so it works even when a mode makes
VS Code hard to use). After each one, quit VS Code fully with Cmd+Q and reopen it.

```bash
python3 -I synth-dragon.py apply                  # normal
python3 -I synth-dragon.py apply --intense
python3 -I synth-dragon.py apply --chaos
python3 -I synth-dragon.py apply --meltdown
python3 -I synth-dragon.py apply --maximal
python3 -I synth-dragon.py apply --steampunk
python3 -I synth-dragon.py apply --steampunk-max
python3 -I synth-dragon.py apply --tesla
python3 -I synth-dragon.py apply --trip
python3 -I synth-dragon.py apply --singularity
python3 -I synth-dragon.py apply --singularity-max
python3 -I synth-dragon.py apply --skyward
python3 -I synth-dragon.py apply --wanderer
python3 -I synth-dragon.py apply --wanderer-smooth
python3 -I synth-dragon.py apply --gateway
python3 -I synth-dragon.py status                 # which mode is on
python3 -I synth-dragon.py remove                 # back to stock VS Code
```

On Windows, use `py -I synth-dragon.py ...` instead of `python3 -I synth-dragon.py ...`,
close every VS Code window before running it, and reopen VS Code afterwards (see the
README). Where this guide says Cmd+Q, quit VS Code fully; macOS-only settings are
marked as such.

Only one mode is on at a time; applying a mode replaces the previous one.

**After every VS Code update** the effect disappears (the update replaces
`workbench.html`). Run your `apply` command again.

## The modes

### Synthwave family (each one builds on the one before)

| Mode | Command | What you see |
|---|---|---|
| Normal | `apply` | A neon pink and cyan grid scrolling along the bottom of each editor. Glowing cursor and selection, pulsing tooltips with a neon underline, turquoise active line number. Works with any color theme. |
| High intensity | `--intense` | Grid 2.7x faster, thicker and brighter, cycling through the rainbow. Rainbow cursor glow, bigger selection glow, rainbow tooltip underline. |
| Max chaos | `--chaos` | Adds lava-lamp blobs drifting over the code, an even faster grid, syntax colors slowly drifting round the color wheel, and a rainbow stripe on the active tab. |
| Meltdown | `--meltdown` | The grid cells fill with an alternating pink and cyan checkerboard. Faster, brighter, striped lava. Faster color cycling on text and line numbers. Rainbow stripe on every tab. |
| Maximal | `--maximal` | Disco: spinning spotlights over the code, a tall checkerboard dance floor, heavy lava, syntax colors cycling every 2 s, full rainbow tabs and status bar, and color cycling in the activity bar, title bar, file lists and terminal text. Testing only; close to unusable on purpose. |

### Electro-punk family (synthwave grid underneath)

| Mode | Command | What you see |
|---|---|---|
| Steampunk | `--steampunk` | About 1891. Brass and copper grid rails with a gaslight glow, two meshing brass gears turning in the bottom-right corner, violet-white lightning striking down from the top of the editor and re-striking in new places, amber selection glow, brass tooltip with an electric underline, Copperplate type on tabs and status bar, brass status bar. |
| Steampunk max | `--steampunk-max` | Steampunk with every dial up: a lightning storm (five branched bolts per strike, four strike patterns per layer, reaching further down), much bigger gears plus a third gear at the top-left, steam rising through the editor, a riveted brass dance floor, brass tab plates with rivets and an electric current racing along the tabs and status bar. |

### Standalone looks (no grid; only the base file underneath)

| Mode | Command | What you see |
|---|---|---|
| Tesla 98 | `--tesla` | Windows 98 meets Tesla's Colorado Springs lab. Gray beveled button tabs with a navy title-bar gradient on the active one, a teal "desktop" activity bar, a white tree-view side bar with navy selection, sunken status bar, yellow tooltips, dithered scrollbars, Tahoma / MS Sans Serif type. The editor is a black CRT with green phosphor text (comments, Copilot suggestions and inlay hints in dim green), scanlines and a rolling refresh band. Two MS Paint-style Tesla coils stand in the bottom corners with lightning arcing between them and sparks crackling up. |
| Trip | `--trip` | A neon trip through a cyberpunk city. A rainbow tunnel zooming toward you, two mandalas turning in opposite directions (their petals make moire patterns) with a breathing all-seeing eye in the middle, neon mushrooms floating up through everything, digital rain, chromatic RGB-split text drifting round the color wheel, holographic tabs, and the whole window cycling color. |

### All-out modes (standalone, GPU heavy)

| Mode | Command | What you see |
|---|---|---|
| Singularity | `--singularity` | Every mode at once, falling into a black hole. A tall rainbow synthwave floor with glowing disco tiles; a black hole in the middle of each editor (a white-hot photon ring, swirling lava and mandala petals); a wormhole of rainbow rings rushing outward forever; disco beams sweeping from the top; mushrooms and steam rising; two big meshing brass gears cycling through the rainbow; the steampunk max lightning storm; digital rain over the whole editor area, tabs included; RGB-split glowing text; holographic tabs and status bar with an electric current; and a color warp that slowly turns the whole editor area round the color wheel. |
| Singularity max | `--singularity-max` | Singularity turned up, with an original centerpiece across the whole editor area: a huge rainbow sphere cut into cells, turning and breathing, its shell shattering into a ring of small rainbow spheres (the same shape again in miniature). On top: twice-as-fast color warp, faster beams, a brighter wormhole, code colors cycling faster with a pulsing glow. Lags visibly on purpose (the overload dial, on by default), with load dials you can turn up (see below). |
| Skyward | `--skyward` | Singularity max plus a spinning Earth in the middle of the rainbow sphere (continents and clouds drifting across it, a breathing blue atmosphere, untouched by the color warp) and a stone spiral staircase winding down from the globe round the whole scene, its steps flowing down it, with stars drifting past. Same dials; heavier by default (smear 800px). The globe and stairs sit over code and over pop-ups that open behind them. |
| Wanderer | `--wanderer` | Skyward with the spiral staircase turning slowly (once every 2 minutes) and a girl with an umbrella, a watercolor ink silhouette with soft rose and blue washes, walking up the turning stairs toward the globe, growing smaller as she climbs, then fading into the portal and starting again (60 s a climb). She stays upright and on the steps. She and the globe sit over code and editor pop-ups; with reduced motion she is hidden. |
| Wanderer smooth | `--wanderer-smooth` | Wanderer tuned to run smoothly: the same turning staircase, umbrella girl, spinning globe and sphere, with the deliberate lag off and fixed-color glows on the sphere and globe (no color cycle on them or on the small spheres). A steady 60 fps in testing. Same coverage of code and pop-ups as Wanderer. |
| Gateway | `--gateway` | A straight stone staircase climbs the middle of the editor into a swirling green portal where the Earth was, with an endless spiral staircase turning on each side (each turn 2.3x the last, so they seem to wind in forever; mirror images, turning opposite ways), all inside the rainbow sphere. Each spiral reaches exactly the portal's middle and never past it. The girl with the umbrella walks up the middle stairs, slowing and shrinking as they recede, and fades into the portal (40 s a climb). The spirals, portal, stairs and girl grow with the screen, so a big monitor looks like the preview. Smooth like Wanderer smooth. They sit over code and editor pop-ups; with reduced motion she is hidden. |


The all-out modes are built to load the GPU as far as they can while staying
smooth (except where lag is the point; see the dials below). Every moving layer
runs on the GPU compositor, so it does not stutter when VS Code is busy.
Singularity was tuned with nothing else running: a full-screen editor at
2560x1440 Retina held a steady 60 fps in Chrome, and one more full-size filter
dropped it to about 57. Measured again while VS Code was already running
singularity on screen, it ran at about 50, so it is at the GPU's limit.

### Load dials (singularity max, Skyward, Wanderer, Wanderer smooth, Gateway)

The top of `synth-dragon-singularity-max.css` (and of `synth-dragon-skyward.css`, `synth-dragon-wanderer*.css` and `synth-dragon-gateway.css`)
has six dials. Edit them, run `apply` again with that file's mode (for example
`apply --skyward`), and restart VS Code:

| Dial | Default | What it does |
|---|---|---|
| `--smax-glow` | `16px` | Glow radius round the sphere, recomputed every frame. |
| `--smax-blur` | `0px` | The sphere breathes in and out of focus by this much. |
| `--smax-haze` | `0px` | Blurs the whole editor area, code included. Even `1px` softens code; for load testing, not working. |
| `--smax-repaint` | `running` | Pulses the code's glow, which redraws every visible line on the CPU each frame. `paused` holds it still. |
| `--smax-overload` | `running` (Wanderer smooth, Gateway: `paused`) | The lag switch. Churns the small spheres and drags a huge soft shadow round the big sphere (and in Skyward flows the steps down the stairs), all repainted every frame, so frames visibly drop. VS Code itself gets sluggish (typing lags). `paused` makes the mode smooth again. |
| `--smax-smear` | `160px` (Skyward, Wanderer: `800px`; Wanderer smooth, Gateway: `0px`) | How far that shadow spreads: the bigger, the slower each frame. Only works while overload is running. |

Frames actually drawn in Chrome at 2560x1440 Retina on the M4: 60 fps with
overload paused; singularity max at its default about 40 fps; Skyward at its
default (800px) between about 14 and 28 fps depending on what else the Mac is
doing. Push smear further for a slideshow. GPU
busy time: about 26% with nothing running, about 80% with this mode. If VS Code
gets too slow to use, apply any other mode from a terminal and restart it. Lengths need a unit (`60px`, not `60`): a value without one makes the
browser drop that whole effect silently. The Mac throttles itself before it gets
too hot, so the dials cannot damage it.

Colors stop meaning things in these modes: the color layer shifts everything, so
errors are not reliably red and git colors drift.

## Rules every mode follows

- **No strobing.** At any spot on screen, brightness changes at most 3 times per
  second, counting every overlapping layer. That is the standard seizure-safety
  limit (WCAG). Lightning re-strikes about once per second per spot, never in
  rapid flashes. Each mode was rendered frame by frame and measured in 10-pixel
  cells; the worst spots came out between 1.0 and 1.9 per second on average.
  All-out modes: 1.0 to 1.7 on average, at most 2.5 in their worst single second
  at the standard's 10% brightness threshold. (At a stricter 5% check, a few
  10-pixel spots in steampunk max reach 3.5.)
- **Text never moves**, so clicks and selections land where they look. (One
  exception from the original theme: hovering a word enlarges it slightly.)
- **Everything added is click-through.**
- **Pop-ups keep working.** Hovers, suggestions and the find widget are never
  clipped or misplaced. Editors inside editors (peek, inline chat, comments) do not
  get a second copy of the effects.
- **macOS Reduce motion** (System Settings > Accessibility > Display) stops every
  animation in every mode. VS Code's own "reduce motion" setting does not, except
  in the all-out modes, where either one stops it.

## Known side effects

- All modes: GPU and battery use go up, the more so further down the tables.
  Every editor and notebook cell runs its own layers. Webviews (Markdown preview,
  extension panels) and notebook outputs draw on top and hide the effects there.
- Singularity, singularity max, Skyward, Wanderer, Wanderer smooth and Gateway: the heaviest modes by far. Expect the fans to spin up and the
  battery to drain on a laptop. If it stutters (for example with VS Code on a
  larger external monitor), switch to another mode.
- All-out modes: the lightning and corner pieces appear only in regular code editors, not
  in diff, merge or multi-file diff views or chat code blocks (several storms out
  of step would add up past the flash limit).
- All-out modes: the falling layer (rain, stars) and the color layer (warp)
  also cover pop-ups inside the editor
  (suggestions, hovers, the find widget). They stay readable and in place, but
  their colors shift.
- All modes: the cursor glow pulses twice a second. It is a few pixels, so it is
  not counted as a flash, but it is the one fast pulse on screen.
- Steampunk max: the top-left gear sits faintly over the line numbers and first
  lines of code.
- Max chaos, meltdown, maximal, trip: color swatches, inlay hints and git colors
  in the gutter shift color along with the text.
- Maximal, steampunk, steampunk max, trip and the all-out modes: the status bar's own color (orange
  while debugging, purple with no folder open) is covered.
- Tesla 98: built for dark themes; activity bar icons may be hard to see in light
  themes. All code is green, so syntax colors are gone on purpose.
- Steampunk, steampunk max: the brass status bar assumes a dark theme.

## Files

| File | Used by |
|---|---|
| `synth-dragon.py` | The installer (apply, status, remove). |
| `synth-dragon.css` | Every mode (the normal look). |
| `synth-dragon-intense.css` | intense, chaos, meltdown, maximal, steampunk, steampunk max |
| `synth-dragon-chaos.css` | chaos, meltdown, maximal |
| `synth-dragon-meltdown.css` | meltdown, maximal |
| `synth-dragon-maximal.css` | maximal |
| `synth-dragon-steampunk.css` | steampunk, steampunk max |
| `synth-dragon-steampunk-max.css` | steampunk max |
| `synth-dragon-tesla.css` | Tesla 98 |
| `synth-dragon-trip.css` | trip |
| `synth-dragon-singularity.css` | singularity |
| `synth-dragon-singularity-max.css` | singularity max (layered on singularity; load dials at the top) |
| `synth-dragon-skyward.css` | Skyward (layered on singularity; same dials at the top) |
| `synth-dragon-wanderer.css` | Wanderer (layered on singularity; same dials at the top) |
| `synth-dragon-wanderer-smooth.css` | Wanderer smooth (layered on singularity; dials at the top, lag off) |
| `synth-dragon-gateway.css` | Gateway (layered on singularity; dials at the top, lag off) |
| `previews/*.gif` | Preview animations of the modes, rendered from the real CSS over made-up demo code. |
| `backup/` | The original `workbench.html` for each VS Code version patched. |

## Troubleshooting

- **No effect after apply:** quit VS Code with Cmd+Q (closing the window is not
  enough) and reopen it. Check `status`.
- **"Permission denied":** allow your terminal app in System Settings > Privacy &
  Security > App Management. Do not use sudo.
- **Something looks broken:** `apply` (normal mode) or `remove`, then Cmd+Q and
  reopen.
- **A mode file was edited and now apply fails:** the script refuses a file with
  an unclosed comment or brace, or anything that could load outside content. The
  error message names the file and line.
