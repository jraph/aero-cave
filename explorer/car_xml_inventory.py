#!/usr/bin/env python3
"""Inventory selected sections in local Justice Canada CAR XML snapshots.

Run with trusted official XML inputs; no network, no full source copy in Git.
Hashes are evidence fingerprints, not semantic-equivalence judgments.
"""
import argparse
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

LIMS = "{http://justice.gc.ca/lims}"
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"

def sha(data):
    return hashlib.sha256(data).hexdigest()

def inventory(path, sections):
    raw = Path(path).read_bytes()
    root = ET.fromstring(raw)
    lang = root.get(XML_LANG)
    instrument = root.findtext("Identification/InstrumentNumber")
    if (lang, instrument) not in {("en", "SOR/96-433"), ("fr", "DORS/96-433")}:
        raise ValueError("expected a Justice Canada CAR XML snapshot")
    date_node = root.find("Identification/ConsolidationDate/Date")
    date = "-".join([date_node.findtext("YYYY"), date_node.findtext("MM").zfill(2),
                     date_node.findtext("DD").zfill(2)])
    result = {"language": lang, "instrument": instrument, "consolidation": date,
              "document_sha256": sha(raw), "root_last_amended": root.get(LIMS + "lastAmendedDate"),
              "sections": {}}
    for label in sorted(set(sections)):
        matches = [e for e in root.iter("Section") if e.findtext("Label") == label]
        if len(matches) != 1:
            raise ValueError(f"{label}: expected exactly one section, found {len(matches)}")
        e = matches[0]
        canonical = ET.canonicalize(ET.tostring(e, encoding="unicode"), strip_text=False)
        result["sections"][label] = {"lims_id": e.get(LIMS + "id"),
                                     "last_amended": e.get(LIMS + "lastAmendedDate"),
                                     "section_xml_sha256": sha(canonical.encode("utf-8"))}
    return result

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("english", type=Path)
    p.add_argument("french", type=Path)
    p.add_argument("--sections", nargs="+", default=["602.126", "605.31", "605.32"])
    a = p.parse_args()
    en, fr = inventory(a.english, a.sections), inventory(a.french, a.sections)
    if (en["language"], fr["language"]) != ("en", "fr") or en["consolidation"] != fr["consolidation"]:
        p.error("expected matched English/French consolidation dates")
    print(json.dumps({"en": en, "fr": fr}, ensure_ascii=False, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
