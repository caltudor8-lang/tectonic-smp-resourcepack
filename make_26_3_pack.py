#!/usr/bin/env python3
"""Builds the one 26.3 server pack (players get it from the join pop-up): Relics' frames + items, the NPC/Echo skins and static,
and the shared bar's font (4 px lower). Run after building those plugins:  python3 make_26_3_pack.py"""
import hashlib, json, os, zipfile
H = os.path.expanduser("~/code/"); OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Tectonic-SMP-26.3.zip")
files = {}
with zipfile.ZipFile(H + "tectonic-relics/build/generated-pack/TectonicRelics-ResourcePack.zip") as z:
    for n in z.namelist():
        if not n.endswith("/") and n != "pack.mcmeta": files[n] = z.read(n)
for part in ("tectonic-npcs/pack", "tectonic-bar/pack"):
    root = H + part
    for d, _, fs in os.walk(root):
        for f in fs:
            p = os.path.join(d, f); n = os.path.relpath(p, root)
            if n == "pack.mcmeta" or f.startswith("."): continue
            if n in files: raise SystemExit("two parts both have " + n)
            files[n] = open(p, "rb").read()
files["pack.mcmeta"] = json.dumps({"pack": {"description": "Tectonic SMP", "min_format": 88, "max_format": 100}}, indent=1).encode()
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for n in sorted(files):
        i = zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; z.writestr(i, files[n])
print(OUT, len(files), "files", os.path.getsize(OUT) // 1024, "KB  sha1", hashlib.sha1(open(OUT, "rb").read()).hexdigest())
