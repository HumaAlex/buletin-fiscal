"""Verifică buletin_fiscal.json cu aceleași reguli ca Tax Help, înainte de publicare.

Rulare: python3 verifica.py   (cod de ieșire 0 = valid; altfel afișează ce nu e în regulă)
O știre respinsă aici ar fi lăsată deoparte și de aplicație, deci nu se publică așa.
"""
import json
import re
import sys
from datetime import datetime
from urllib.parse import urlsplit

DOMENII = ("monitoruloficial.ro", "anaf.ro", "mfinante.gov.ro", "legislatie.just.ro", "gov.ro",
           "cdep.ro", "senat.ro", "mmuncii.ro", "cnpp.ro", "cnas.ro", "inspectiamuncii.ro", "bnr.ro")
STARI = {"proiect", "adoptat", "in_vigoare"}
DATA = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def oficial(link):
    p = urlsplit(link)
    g = (p.hostname or "").lower()
    return p.scheme == "https" and any(g == d or g.endswith("." + d) for d in DOMENII)


def main(cale="buletin_fiscal.json"):
    erori = []
    raw = open(cale, "rb").read()
    if len(raw) > 2 * 1024 * 1024:
        erori.append("fișier peste 2 MB")
    d = json.loads(raw.decode("utf-8"))
    if d.get("format") != 1:
        erori.append("format diferit de 1")
    datetime.fromisoformat(d["actualizat"])
    ids = set()
    for i, s in enumerate(d["stiri"]):
        e = f"știrea {i} ({s.get('id')})"
        for c in ("id", "titlu", "ce_se_schimba", "stare"):
            if not isinstance(s.get(c), str) or not s[c].strip():
                erori.append(f"{e}: lipsește {c}")
        if s.get("id") in ids:
            erori.append(f"{e}: id repetat")
        ids.add(s.get("id"))
        if s.get("stare") not in STARI:
            erori.append(f"{e}: stare necunoscută")
        for c in ("de_la", "publicat"):
            v = s.get(c)
            if v not in (None, "") and not (isinstance(v, str) and DATA.match(v)):
                erori.append(f"{e}: {c} nu e AAAA-LL-ZZ")
        if not s.get("surse"):
            erori.append(f"{e}: fără sursă")
        for u in s.get("surse") or []:
            if not u.get("nume") or not oficial(u.get("link", "")):
                erori.append(f"{e}: sursă neoficială sau incompletă: {u}")
        if not isinstance(s.get("etichete", []), list):
            erori.append(f"{e}: etichete greșite")
    for x in erori:
        print(x)
    print(f"{len(d['stiri'])} știri, {len(erori)} probleme")
    return 1 if erori else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
