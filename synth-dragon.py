#!/usr/bin/env python3
"""Apply or remove the neon grid CSS in VS Code without a loader extension.

A replacement for "Custom CSS and JS Loader" for a CSS-only theme:
  * VS Code's Content-Security-Policy is never touched. The CSS goes in as an
    inline <style>, which the existing policy already allows (style-src 'unsafe-inline').
  * Only local files next to this script are injected: synth-dragon.css, plus
    synth-dragon-intense.css with --intense, plus synth-dragon-chaos.css with --chaos,
    plus synth-dragon-meltdown.css with --meltdown, plus synth-dragon-maximal.css
    with --maximal; or one standalone look on the base file: synth-dragon-trip.css
    with --trip, synth-dragon-tesla.css with --tesla; or intense plus
    synth-dragon-steampunk.css (--steampunk), plus synth-dragon-steampunk-max.css
    (--steampunk-max); or one of the all-out modes on the base file:
    synth-dragon-singularity.css (--singularity), plus synth-dragon-singularity-max.css
    (--singularity-max), synth-dragon-dmt-2013.css (--dmt-2013) or
    synth-dragon-dmt-2013-2.css (--dmt-2013-2) or
    synth-dragon-dmt-2013-nolag.css (--dmt-2013-nolag) or
    synth-dragon-true-dmt.css (--true-dmt). No JS, no URLs, no
    settings, so no workspace or repo can change what is loaded.
  * The CSS is checked before injecting (no '<', backslashes, @import, url(), network URLs...).

Usage (macOS / Linux: python3, Windows: py):
  python3 -I synth-dragon.py apply    # inject (re-run after every VS Code update)
  python3 -I synth-dragon.py apply --intense   # also layer synth-dragon-intense.css on top
  python3 -I synth-dragon.py apply --chaos     # intense plus synth-dragon-chaos.css (max chaos)
  python3 -I synth-dragon.py apply --meltdown  # chaos plus synth-dragon-meltdown.css
  python3 -I synth-dragon.py apply --maximal   # meltdown plus synth-dragon-maximal.css (testing)
  python3 -I synth-dragon.py apply --trip      # standalone: DMT / mushroom cyberpunk trip, no grid
  python3 -I synth-dragon.py apply --tesla     # standalone: Windows 98 hacker + Tesla coils, no grid
  python3 -I synth-dragon.py apply --steampunk      # brass, gears, lightning over the grid
  python3 -I synth-dragon.py apply --steampunk-max  # steampunk with every dial turned up
  python3 -I synth-dragon.py apply --singularity    # standalone: every mode at once, GPU heavy
  python3 -I synth-dragon.py apply --singularity-max  # singularity turned up, rainbow sphere, load dials
  python3 -I synth-dragon.py apply --dmt-2013         # singularity max plus a spinning Earth and spiral stairs
  python3 -I synth-dragon.py apply --dmt-2013-2       # dmt-2013 with turning stairs and an umbrella girl climbing
  python3 -I synth-dragon.py apply --dmt-2013-nolag   # dmt-2013-2 tuned to run smoothly (no deliberate lag)
  python3 -I synth-dragon.py apply --true-dmt         # center stairs into a green portal, spirals either side
  python3 -I synth-dragon.py remove   # take it out again
  python3 -I synth-dragon.py status   # show whether it is applied and the CSP is intact

Set VSCODE_APP to the VS Code install folder (or the .app bundle on macOS) if it is not
found automatically. Fully quit and reopen VS Code after apply/remove.
"""

import glob
import json
import os
import re
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
CSS_PATH = os.path.join(HERE, "synth-dragon.css")
INTENSE_PATH = os.path.join(HERE, "synth-dragon-intense.css")  # optional, used with --intense
INTENSE_MARK = "/* SYNTH-DRAGON MODE: INTENSE */"
CHAOS_PATH = os.path.join(HERE, "synth-dragon-chaos.css")  # optional, used with --chaos
CHAOS_MARK = "/* SYNTH-DRAGON MODE: CHAOS */"
MELTDOWN_PATH = os.path.join(HERE, "synth-dragon-meltdown.css")  # optional, used with --meltdown
MELTDOWN_MARK = "/* SYNTH-DRAGON MODE: MELTDOWN */"
MAXIMAL_PATH = os.path.join(HERE, "synth-dragon-maximal.css")  # optional, used with --maximal
MAXIMAL_MARK = "/* SYNTH-DRAGON MODE: MAXIMAL */"
TRIP_PATH = os.path.join(HERE, "synth-dragon-trip.css")  # optional, used with --trip
TRIP_MARK = "/* SYNTH-DRAGON MODE: TRIP */"
TESLA_PATH = os.path.join(HERE, "synth-dragon-tesla.css")  # optional, used with --tesla
TESLA_MARK = "/* SYNTH-DRAGON MODE: TESLA */"
STEAMPUNK_PATH = os.path.join(HERE, "synth-dragon-steampunk.css")  # optional, --steampunk
STEAMPUNK_MARK = "/* SYNTH-DRAGON MODE: STEAMPUNK */"
STEAMPUNK_MAX_PATH = os.path.join(HERE, "synth-dragon-steampunk-max.css")  # optional, --steampunk-max
STEAMPUNK_MAX_MARK = "/* SYNTH-DRAGON MODE: STEAMPUNK MAX */"
SINGULARITY_PATH = os.path.join(HERE, "synth-dragon-singularity.css")  # optional, --singularity
SINGULARITY_MARK = "/* SYNTH-DRAGON MODE: SINGULARITY */"
SINGULARITY_MAX_PATH = os.path.join(HERE, "synth-dragon-singularity-max.css")  # optional, --singularity-max
SINGULARITY_MAX_MARK = "/* SYNTH-DRAGON MODE: SINGULARITY MAX */"
DMT_2013_PATH = os.path.join(HERE, "synth-dragon-dmt-2013.css")  # optional, --dmt-2013
DMT_2013_MARK = "/* SYNTH-DRAGON MODE: DMT 2013 */"
DMT_2013_2_PATH = os.path.join(HERE, "synth-dragon-dmt-2013-2.css")  # optional, --dmt-2013-2
DMT_2013_2_MARK = "/* SYNTH-DRAGON MODE: DMT 2013 2 */"
DMT_2013_NOLAG_PATH = os.path.join(HERE, "synth-dragon-dmt-2013-nolag.css")  # optional, --dmt-2013-nolag
DMT_2013_NOLAG_MARK = "/* SYNTH-DRAGON MODE: DMT 2013 NOLAG */"
TRUE_DMT_PATH = os.path.join(HERE, "synth-dragon-true-dmt.css")  # optional, --true-dmt
TRUE_DMT_MARK = "/* SYNTH-DRAGON MODE: TRUE DMT */"
# Each mode lists the extra files layered after synth-dragon.css, in order (later wins).
MODES = {
    "normal": [],
    "HIGH INTENSITY": [(INTENSE_MARK, INTENSE_PATH)],
    "MAX CHAOS": [(INTENSE_MARK, INTENSE_PATH), (CHAOS_MARK, CHAOS_PATH)],
    "MELTDOWN": [(INTENSE_MARK, INTENSE_PATH), (CHAOS_MARK, CHAOS_PATH),
                 (MELTDOWN_MARK, MELTDOWN_PATH)],
    "MAXIMAL": [(INTENSE_MARK, INTENSE_PATH), (CHAOS_MARK, CHAOS_PATH),
                (MELTDOWN_MARK, MELTDOWN_PATH), (MAXIMAL_MARK, MAXIMAL_PATH)],
    # Standalone looks: only the base file underneath, the grid switched off.
    "TRIP": [(TRIP_MARK, TRIP_PATH)],
    "TESLA 98": [(TESLA_MARK, TESLA_PATH)],
    # Electro-punk over the synthwave grid, and its turned-up version.
    "STEAMPUNK": [(INTENSE_MARK, INTENSE_PATH), (STEAMPUNK_MARK, STEAMPUNK_PATH)],
    "STEAMPUNK MAX": [(INTENSE_MARK, INTENSE_PATH), (STEAMPUNK_MARK, STEAMPUNK_PATH),
                      (STEAMPUNK_MAX_MARK, STEAMPUNK_MAX_PATH)],
    # Everything at once, standalone on the base file.
    "SINGULARITY": [(SINGULARITY_MARK, SINGULARITY_PATH)],
    "SINGULARITY MAX": [(SINGULARITY_MARK, SINGULARITY_PATH),
                        (SINGULARITY_MAX_MARK, SINGULARITY_MAX_PATH)],
    "DMT 2013": [(SINGULARITY_MARK, SINGULARITY_PATH), (DMT_2013_MARK, DMT_2013_PATH)],
    "DMT 2013 2": [(SINGULARITY_MARK, SINGULARITY_PATH), (DMT_2013_2_MARK, DMT_2013_2_PATH)],
    "DMT 2013 NOLAG": [(SINGULARITY_MARK, SINGULARITY_PATH), (DMT_2013_NOLAG_MARK, DMT_2013_NOLAG_PATH)],
    "TRUE DMT": [(SINGULARITY_MARK, SINGULARITY_PATH), (TRUE_DMT_MARK, TRUE_DMT_PATH)],
}


def mode_of(html):
    if TRUE_DMT_MARK in html:  # before SINGULARITY: it includes that file
        return "TRUE DMT"
    if DMT_2013_NOLAG_MARK in html:  # before SINGULARITY: it includes that file
        return "DMT 2013 NOLAG"
    if DMT_2013_2_MARK in html:  # before SINGULARITY: it includes that file
        return "DMT 2013 2"
    if DMT_2013_MARK in html:  # before SINGULARITY: it includes that file
        return "DMT 2013"
    if SINGULARITY_MAX_MARK in html:  # before SINGULARITY: it includes that file
        return "SINGULARITY MAX"
    if SINGULARITY_MARK in html:
        return "SINGULARITY"
    if STEAMPUNK_MAX_MARK in html:
        return "STEAMPUNK MAX"
    if STEAMPUNK_MARK in html:
        return "STEAMPUNK"
    if TRIP_MARK in html:
        return "TRIP"
    if TESLA_MARK in html:
        return "TESLA 98"
    if MAXIMAL_MARK in html:
        return "MAXIMAL"
    if MELTDOWN_MARK in html:
        return "MELTDOWN"
    if CHAOS_MARK in html:
        return "MAX CHAOS"
    if INTENSE_MARK in html:
        return "HIGH INTENSITY"
    return "normal"

BACKUP_DIR = os.path.join(HERE, "backup")

WORKBENCH_SUBPATHS = [
    os.path.join("out", "vs", "code", "electron-browser", "workbench", "workbench.html"),
    os.path.join("out", "vs", "code", "electron-sandbox", "workbench", "workbench.html"),
]

START = "<!-- SYNTH-DRAGON-CSS-START -->"
END = "<!-- SYNTH-DRAGON-CSS-END -->"
BLOCK_RE = re.compile(re.escape(START) + r".*?" + re.escape(END) + r"\r?\n?", re.DOTALL)
CSP_RE = re.compile(r'<meta\s+http-equiv="Content-Security-Policy"\s+content="([^"]*)"', re.IGNORECASE)

# Anything that could leave the <style> tag, load a remote resource, or run code.
FORBIDDEN_CSS = [
    (re.compile(r"<"), "'<' (could close the <style> tag)"),
    (re.compile(r"\\"), "a backslash escape (can disguise url/@import)"),
    (re.compile(r"\b(?:image|image-set|src)\s*\(", re.IGNORECASE), "image()/image-set()/src() (can load resources)"),
    (re.compile(r"@import", re.IGNORECASE), "@import"),
    (re.compile(r"url\s*\(", re.IGNORECASE), "url()"),
    (re.compile(r"(?:https?|ftp|wss?):", re.IGNORECASE), "a network URL"),
    (re.compile(r"expression\s*\(", re.IGNORECASE), "expression()"),
    (re.compile(r"-moz-binding|behavior\s*:", re.IGNORECASE), "a binding/behavior"),
]


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


# ---- Finding VS Code ---------------------------------------------------------

def install_roots():
    """Folders where VS Code is usually installed on this OS."""
    if os.environ.get("VSCODE_APP"):
        return [os.environ["VSCODE_APP"]]
    if sys.platform == "darwin":
        return ["/Applications/Visual Studio Code.app",
                os.path.expanduser("~/Applications/Visual Studio Code.app")]
    if sys.platform == "win32":
        roots = []
        for var, parts in (("LOCALAPPDATA", ("Programs", "Microsoft VS Code")),   # per-user installer
                           ("ProgramW6432", ("Microsoft VS Code",)),               # all-users, seen from 32-bit Python
                           ("ProgramFiles", ("Microsoft VS Code",)),               # all-users installer
                           ("ProgramFiles(x86)", ("Microsoft VS Code",)),
                           ("SCOOP", ("apps", "vscode", "current")),               # scoop, custom location
                           ("USERPROFILE", ("scoop", "apps", "vscode", "current")),
                           ("ProgramData", ("scoop", "apps", "vscode", "current"))):  # scoop --global
            base = os.environ.get(var)
            if base:
                root = os.path.join(base, *parts)
                if root not in roots:
                    roots.append(root)
        return roots
    return ["/usr/share/code", "/opt/visual-studio-code", "/usr/lib/code"]


def app_dirs_under(root):
    """VS Code's 'app' folder(s) inside an install root.

    macOS keeps it in Contents/Resources/app. Windows and Linux keep it in resources/app,
    and newer Windows builds may put that inside a per-version subfolder.
    """
    patterns = [
        os.path.join(root, "Contents", "Resources", "app"),
        os.path.join(root, "resources", "app"),
        os.path.join(glob.escape(root), "*", "resources", "app"),
    ]
    found, seen = [], set()
    for pattern in patterns:
        for path in sorted(glob.glob(pattern)) if "*" in pattern else [pattern]:
            try:
                st = os.stat(os.path.join(path, "package.json"))
            except OSError:
                continue
            # The same folder can match twice on case-insensitive disks (macOS, Windows).
            if (st.st_dev, st.st_ino) not in seen:
                seen.add((st.st_dev, st.st_ino))
                found.append(path)
    return found


def version_of(app_dir):
    try:
        with open(os.path.join(app_dir, "package.json"), encoding="utf-8") as f:
            version = str(json.load(f).get("version", ""))
    except (OSError, ValueError, AttributeError):
        return None
    if not re.fullmatch(r"[\w.\-]+", version) or version in (".", ".."):
        return None
    return version


def version_key(version):
    return tuple(int(part) if part.isdigit() else 0 for part in re.split(r"[.\-]", version))


def find_installs():
    """Return [(workbench_html, version)] for every VS Code copy found, newest first.

    All of them are handled, because it is not possible to tell from the files alone which
    copy VS Code runs (Windows can keep a leftover or pending update folder next to the
    active one). Patching an unused copy is harmless.
    """
    found, seen = [], set()
    for root in install_roots():
        for app_dir in app_dirs_under(root):
            version = version_of(app_dir)
            html = next((os.path.join(app_dir, sub) for sub in WORKBENCH_SUBPATHS
                         if os.path.isfile(os.path.join(app_dir, sub))), None)
            if not (version and html):
                continue
            st = os.stat(html)
            if (st.st_dev, st.st_ino) in seen:
                continue
            seen.add((st.st_dev, st.st_ino))
            found.append((version_key(version), html, version))
    if not found:
        where = ", ".join(install_roots()) or "(no known locations)"
        fail(f"could not find VS Code in: {where}. Set VSCODE_APP to its install folder.")
    found.sort(reverse=True)
    return [(html, version) for _, html, version in found]


# ---- File helpers (newline="" keeps Windows line endings byte-for-byte) --------

def read(path, encoding="utf-8"):
    with open(path, encoding=encoding, newline="") as f:
        return f.read()


def replace_with_retry(src, dst):
    """os.replace, retried briefly: on Windows, antivirus or a closing VS Code can hold the file."""
    for attempt in range(5):
        try:
            os.replace(src, dst)
            return
        except PermissionError:
            if sys.platform != "win32" or attempt == 4:
                raise
            time.sleep(0.4)


def write_atomic(path, content, mode=None):
    """Write via a temp file in the same folder, then rename, so VS Code never sees half a file."""
    if mode is None:
        mode = os.stat(path).st_mode & 0o777
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix=".synth-dragon-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(content)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp, mode)
        replace_with_retry(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def backup_path(version):
    return os.path.join(BACKUP_DIR, f"workbench.{version}.html")


def backup_original(clean_html, version):
    """Keep one untouched copy per VS Code version, outside the install folder."""
    os.makedirs(BACKUP_DIR, exist_ok=True)
    dest = backup_path(version)
    if not os.path.exists(dest):
        write_atomic(dest, clean_html, mode=0o644)
    return dest


# ---- Checks ------------------------------------------------------------------

def csp_of(html):
    match = CSP_RE.search(html)
    return match.group(1) if match else None


def csp_allows_inline_styles(html):
    """True only if the CSP is present and its style-src allows inline styles."""
    csp = csp_of(html)
    if csp is None:
        return False
    for directive in csp.split(";"):
        parts = directive.split()
        if parts and parts[0] == "style-src":
            return "'unsafe-inline'" in parts[1:]
    return False


def load_css(path=CSS_PATH):
    if not os.path.isfile(path):
        fail(f"{path} not found")
    css = read(path, encoding="utf-8-sig")  # utf-8-sig drops a BOM some editors add
    if not css.strip():
        fail(f"{path} is empty")
    for pattern, label in FORBIDDEN_CSS:
        hit = pattern.search(css)
        if hit:
            line = css.count("\n", 0, hit.start()) + 1
            fail(f"{path} line {line} contains {label}; refusing to inject it")
    # An unclosed comment or block would silently swallow whatever comes after it
    # (for example the intense rules), so require each file to be balanced on its own.
    no_comments = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)
    if "/*" in no_comments or "*/" in no_comments:
        fail(f"{path} has an unclosed /* comment */; refusing to inject it")
    if no_comments.count("{") != no_comments.count("}"):
        fail(f"{path} has unbalanced {{ }} braces; refusing to inject it")
    return css


# ---- Commands ----------------------------------------------------------------

def check_markers(html, html_path):
    """Refuse to touch a file with a half-removed block (START without END or the reverse)."""
    starts, ends = html.count(START), html.count(END)
    if starts != ends or starts > 1:
        fail(f"{html_path} has {starts} start and {ends} end markers, so an earlier edit was cut short. "
             f"Reinstall VS Code, or restore the original from {BACKUP_DIR} if one exists.")


def apply_one(html_path, version, css):
    html = read(html_path)
    check_markers(html, html_path)
    clean = BLOCK_RE.sub("", html)

    if not csp_allows_inline_styles(clean):
        fail(f"{html_path}: VS Code's Content-Security-Policy is missing or no longer allows inline "
             "styles. Not patching; the CSS would not load and the file may already be modified by "
             "something else.")
    if clean.count("</head>") != 1:
        fail(f"{html_path}: unexpected layout (expected exactly one </head>); not patching")

    backup = backup_original(clean, version)
    newline = "\r\n" if "\r\n" in clean else "\n"
    body = css.replace("\r\n", "\n").replace("\n", newline)
    block = newline.join([START, "<style>", body, "</style>", END, ""])
    patched = clean.replace("</head>", block + "</head>", 1)
    write_atomic(html_path, patched)

    after = read(html_path)
    if not (csp_of(after) == csp_of(clean) and START in after and END in after):
        write_atomic(html_path, clean)
        fail(f"{html_path}: verification failed after writing; restored the previous file")

    print(f"Applied to VS Code {version}: {html_path}")
    print(f"  Content-Security-Policy unchanged. Original kept at {backup}")


def apply(mode="normal"):
    css = load_css()
    # Extra files come after the normal CSS, so their rules override; each mark lets
    # status report the mode. Every file is loaded (and checked) before anything is written.
    for mark, path in MODES[mode]:
        css = css + "\n" + mark + "\n" + load_css(path)
    for html_path, version in find_installs():
        apply_one(html_path, version, css)
    print("Mode: " + mode)
    print("Quit VS Code fully and reopen it. Expect the 'installation appears to be corrupt' notice.")


def remove():
    for html_path, version in find_installs():
        html = read(html_path)
        if START not in html and END not in html:
            print(f"Not applied to VS Code {version}: {html_path}")
            continue
        check_markers(html, html_path)
        write_atomic(html_path, BLOCK_RE.sub("", html))
        if START in read(html_path):
            fail(f"{html_path}: removal did not take effect")
        print(f"Removed from VS Code {version}: {html_path}")
    print("Quit VS Code fully and reopen it.")


def status():
    for html_path, version in find_installs():
        html = read(html_path)
        print(f"VS Code {version}: {html_path}")
        if START not in html:
            print("  Neon grid CSS: not applied")
        else:
            print("  Neon grid CSS: applied (" + mode_of(html) + " mode)")
        current = csp_of(html)
        if current is None:
            csp_state = "MISSING"
        elif os.path.isfile(backup_path(version)):
            same = current == csp_of(read(backup_path(version)))
            csp_state = "intact (matches original)" if same else "CHANGED from original"
        else:
            csp_state = "present (no backup for this version to compare against)"
        print("  Content-Security-Policy: " + csp_state)


def permission_hint():
    if sys.platform == "win32":
        return ("Close every VS Code window and try again. If VS Code is installed for all users "
                "(Program Files), the file needs an Administrator terminal; the per-user installer avoids that.")
    if sys.platform == "darwin":
        return ("Allow your terminal app to modify apps (System Settings > Privacy & Security > "
                "App Management). Do not use sudo.")
    return "Check who owns the VS Code install folder. Do not use sudo."


def main():
    args = sys.argv[1:]
    commands = {
        ("apply",): apply,
        ("apply", "--intense"): lambda: apply("HIGH INTENSITY"),
        ("apply", "--chaos"): lambda: apply("MAX CHAOS"),
        ("apply", "--meltdown"): lambda: apply("MELTDOWN"),
        ("apply", "--maximal"): lambda: apply("MAXIMAL"),
        ("apply", "--trip"): lambda: apply("TRIP"),
        ("apply", "--tesla"): lambda: apply("TESLA 98"),
        ("apply", "--steampunk"): lambda: apply("STEAMPUNK"),
        ("apply", "--steampunk-max"): lambda: apply("STEAMPUNK MAX"),
        ("apply", "--singularity"): lambda: apply("SINGULARITY"),
        ("apply", "--singularity-max"): lambda: apply("SINGULARITY MAX"),
        ("apply", "--dmt-2013"): lambda: apply("DMT 2013"),
        ("apply", "--dmt-2013-2"): lambda: apply("DMT 2013 2"),
        ("apply", "--dmt-2013-nolag"): lambda: apply("DMT 2013 NOLAG"),
        ("apply", "--true-dmt"): lambda: apply("TRUE DMT"),
        ("remove",): remove,
        ("status",): status,
    }
    command = commands.get(tuple(args))
    if command is None:
        print(__doc__.strip(), file=sys.stderr)
        sys.exit(2)
    try:
        command()
    except PermissionError as e:
        fail(f"permission denied for {e.filename}. {permission_hint()}")


if __name__ == "__main__":
    main()
