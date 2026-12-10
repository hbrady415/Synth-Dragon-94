# VS Code Neon Grid

A scrolling synthwave grid and neon glow effects for VS Code, applied with a small
Python script instead of a CSS-loader extension. Works with any color theme.

Based on `epic-80s-transitions.css` from
[Awaken the Synth-Dragon](https://github.com/amunrarara/synthdragon-vscode-theme)
(MIT). This is an independent fork, not the official theme.

![Animated demo: glowing cursor, glowing selection, pulsing tooltip with neon underline, and the scrolling grid](demo.gif)

*The code in the demo is made up for the GIF and is not from any real project. The GIF
is rendered from this repository's `synth-dragon.css` in a mock editor, so VS Code itself
looks slightly different around it (tabs, fonts, minimap).*

## What you get

- A neon grid scrolling along the bottom of each editor, drawn with CSS gradients only.
- Glowing cursor, glowing selection, pulsing tooltips, highlighted active line number.
- Smooth on Retina and standard 1080p monitors; animations stop when the OS
  "Reduce motion" setting is on.

## What it does to your system (read this first)

- **It modifies VS Code's own files.** `apply` adds one `<style>` block to VS Code's
  `workbench.html`. VS Code will report that "your installation appears to be corrupt"
  and show `[Unsupported]` in the title bar. Choose "Don't Show Again".
- **VS Code updates undo it.** Run `apply` again after each update.
- **VS Code's Content-Security-Policy is left intact.** Loader extensions such as
  "Custom CSS and JS Loader" delete it; this script refuses to run if it is missing.
- **Only plain CSS, from one local file.** No JavaScript, no network requests, no
  settings. The script refuses CSS containing `<`, backslashes, `@import`, `url(`,
  `image(`, `image-set(`, `src(`, network URLs or `expression(`, so the file cannot load
  anything remote or break out of the style block.
- **Reversible.** `remove` takes the block out again; an untouched copy of the original
  file is kept in `backup/` for each VS Code version.
- Your employer's IT or security policy may not allow modifying installed applications
  on work machines. Check before using it there.

## Requirements

- VS Code (tested on 1.106).
- Python 3.8 or later (standard library only).
- macOS or Windows. Linux install paths are included but untested.

## Install

Clone or download this repository somewhere permanent (the `backup/` folder is created
next to the script), then close VS Code.

**macOS** (Terminal):

    python3 -I synth-dragon.py apply

If macOS asks to let Terminal modify apps, allow it, or turn on Terminal under
System Settings > Privacy & Security > App Management. Do not use sudo.

**Windows** (PowerShell or Command Prompt, in the repository folder):

    py -I synth-dragon.py apply

(`py` comes with the installer from python.org; if typing `python` opens the Microsoft
Store instead, install Python from python.org.) Close every VS Code window first. The per-user installer (the default from
code.visualstudio.com) needs no admin rights. If VS Code is installed for all users
under Program Files, run the terminal as Administrator.

Then reopen VS Code.

The script patches every copy of VS Code it finds in the usual install locations
(Windows can keep an old or pending-update copy next to the active one), and prints
each path it changed.

If VS Code is somewhere unusual, point the script at the install folder (the `.app`
bundle on macOS):

    # macOS
    VSCODE_APP="/path/to/Visual Studio Code.app" python3 -I synth-dragon.py apply

    # Windows PowerShell
    $env:VSCODE_APP = "C:\path\to\Microsoft VS Code"
    py -I synth-dragon.py apply

    :: Windows Command Prompt
    set "VSCODE_APP=C:\path\to\Microsoft VS Code"
    py -I synth-dragon.py apply

## Check, update, remove

    python3 -I synth-dragon.py status    # Windows: py -I synth-dragon.py status
    python3 -I synth-dragon.py apply     # after every VS Code update, or after editing the CSS
    python3 -I synth-dragon.py remove    # undo; then fully quit and reopen VS Code

## Customizing

Edit `synth-dragon.css` and run `apply` again; it replaces the previous block.
The grid's tilt and line thickness are tuned together: perspective squeezes lines as
they recede, and lines thinner than one screen pixel flicker while moving. If you change
the tilt, keep the far lines at least about 1 pixel thick.

## Forking or contributing without exposing your identity

Git stamps every commit with a name, an email and a time zone, and those are public
forever once pushed. If your global git settings are for work (work email, work signing
key), set a separate identity for this repository only before your first commit:

    cd vscode-neon-grid
    git config user.name "your-handle"
    git config user.email "your-id+your-handle@users.noreply.github.com"
    git config commit.gpgsign false
    git config tag.gpgsign false

- Use the noreply address GitHub shows under Settings > Emails, so commits link to your
  account without showing a real email. Turning on "Keep my email addresses private" and
  "Block command line pushes that expose my email" there makes GitHub refuse pushes that
  would leak it.
- `commit.gpgsign false` stops git signing these commits with a key from your global
  settings (often a work key). Set `user.signingkey` to a personal key instead if you
  want signed commits.
- These settings apply to this repository only (`.git/config`, which is never pushed).
  Check them with `git config --local --list` and check a commit with
  `git log -1 --format='%an <%ae>'` before pushing.
- To push to a personal GitHub account from a machine signed in to a work one, use an
  SSH key or personal access token that belongs to the personal account.
- Keep `backup/` out of the repository (it is in `.gitignore`): it holds a copy of your
  local VS Code `workbench.html`.

## Credits

- Original CSS: Awaken the Synth-Dragon by sundragontech, itself a fork of the
  Synthwave '84 and Fluoromachine themes. MIT licensed; see `LICENSE`.
- Changes in this fork: removed the remote Google Fonts import and an invisible
  animated element that covered code and blocked clicks, fixed hidden tooltips catching
  clicks, added the scrolling grid, reduced-motion support, and the apply script.
