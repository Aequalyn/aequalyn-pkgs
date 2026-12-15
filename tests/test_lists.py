#!/usr/bin/env python3
"""python3 tests/test_lists.py -- the combined desktop list is the split lists, nothing more or less:
installers and ISO builds that fall back to lists/desktop.packages must bake the same packages
as the ones reading desktop-common + compositor-*"""
import pathlib, sys

LISTS = pathlib.Path(__file__).resolve().parent.parent / "lists"
fails = 0


def ok(cond, what):
    global fails
    if not cond:
        fails += 1
        print("FAIL", what)


def names(f):
    return [l.split("#")[0].strip() for l in f.read_text().splitlines() if l.split("#")[0].strip()]


combined = names(LISTS / "desktop.packages")
split = []
for f in ("desktop-common", "compositor-hyprland", "compositor-niri", "compositor-labwc", "gaming-session"):
    split += names(LISTS / f"{f}.packages")
ok(set(combined) == set(split),
   f"combined == split union (missing from combined: {sorted(set(split) - set(combined))}, "
   f"only in combined: {sorted(set(combined) - set(split))})")
ok(len(combined) == len(set(combined)), "no package twice in the combined list")
for f in ("base", "desktop-common", "desktop", "offline-extra", "aur", "local", "gaming-session", "compositor-hyprland", "compositor-niri", "compositor-labwc"):
    got = names(LISTS / f"{f}.packages")
    ok(len(got) == len(set(got)), f"no package twice in {f}.packages")

print("lists:", "ok" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)
