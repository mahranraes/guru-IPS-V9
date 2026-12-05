#!/usr/bin/env python3
"""Konversi dokumen master IPS (.docx) -> www/master-data.js. Jalankan: python3 scripts/build_data.py"""
import re, json, subprocess, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src = root / "scripts" / "sumber-master-ips.docx"
html = subprocess.check_output(["pandoc", str(src), "-t", "html", "--wrap=none"]).decode("utf-8")
strip = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()
GRP = {"I":"Landasan dan CP","II":"Landasan dan CP","III":"Landasan dan CP","IV":"TP, ATP, dan peta materi","V":"TP, ATP, dan peta materi",
       "VI":"Program dan asesmen","VII":"Program dan asesmen","VIII":"Modul ajar","IX":"Modul ajar","X":"Modul ajar",
       "XI":"Asesmen dan administrasi","XII":"Asesmen dan administrasi","XIII":"Asesmen dan administrasi"}
MOD = re.compile(r"^(VII|VIII|IX)-M\d+\s*\|\s*(.+)$")
bab, mod, sk = [], {}, {}
cur = {"i": "c0", "t": "Sampul", "g": "Pengantar", "h": ""}
bab.append(cur)
for part in re.split(r"(?=<h[12][ >])", html):
    m = re.match(r"<h([12])[^>]*>(.*?)</h\1>(.*)", part, re.S)
    if not m:
        cur["h"] += part; continue
    lvl, title, body = m.group(1), strip(m.group(2)), m.group(3)
    if lvl == "1":
        r = re.match(r"BAGIAN ([IVX]+)\.", title)
        g = GRP.get(r.group(1)) if r else ("Lampiran" if title.startswith("LAMPIRAN") else "Pengantar")
        cur = {"i": f"c{len(bab)}", "t": title, "g": g, "h": body}
        bab.append(cur)
    else:
        mm = MOD.match(title)
        if mm and cur["g"] == "Lampiran":
            sk[title.split("|")[0].strip()] = body
        elif mm:
            i = title.split("|")[0].strip()
            mod[i] = {"i": i, "t": mm.group(2).strip(), "k": mm.group(1), "h": body}
        else:
            cur["h"] += f"<h2>{title}</h2>{body}"
for i, m in mod.items():
    m["sk"] = sk.get(i, "")
mods = sorted(mod.values(), key=lambda m: (["VII","VIII","IX"].index(m["k"]), int(m["i"].split("M")[1])))
bab = [b for b in bab if strip(b["h"]) or b["t"] == "Sampul"]
out = root / "www" / "master-data.js"
out.write_text("window.MD=" + json.dumps({"bab": bab, "mod": mods}, ensure_ascii=False, separators=(",", ":")) + ";", encoding="utf-8")
print("bab:", len(bab), "| modul:", len(mods), "| skenario terpasang:", sum(1 for m in mods if m["sk"]), "| ukuran KB:", out.stat().st_size // 1024)
for k in ("VII", "VIII", "IX"): print(k, sum(1 for m in mods if m["k"] == k))
