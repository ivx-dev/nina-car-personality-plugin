#!/usr/bin/env python3
"""Is this image built on the car's director? Read from its content, never from its name.

    python3 scripts/built_on.py NINA_NARRATIVES DOMAINS IMAGE_DIR     exit 1, with the names, when it is not

What the car's director is comes from nina-narratives, not from a list typed here: every rule of its three units for
the car (ontology/policy/authority, ontology/policy/driving, ontology/policy/judging) is one of the director's rules, and every rule its
director hides from her ontology (the `hiding (...)` of its include line) is none of them. An image built on
another director (her personality's at home) has the hidden rules and lacks the units' own.

This catches a wrong build or a wrong plugin. It is no protection against somebody who writes the image: the
image's own integrity is the platform's (the read-only image, later a signature).
"""
import json
import re
import sys
from pathlib import Path

UNITS = ("ontology/policy/authority/authority.llp", "ontology/policy/driving/driving.llp",
         "ontology/policy/judging/judging.llp")
RULE = re.compile(r"^\s*([a-z][a-z0-9_]*)\s*\[[a-z]+\]\s*:", re.M)
HIDING = re.compile(r'include\s+"ontology/ontology\.llp"\s+hiding\s*\(([^)]*)\)')


def expected(narratives, domains):
    """(the rules the director must have, the rules it must not), read from the sources."""
    must = set()
    for unit in UNITS:
        names = RULE.findall((Path(narratives) / unit).read_text())
        if not names:
            raise SystemExit("built_on: no rule read from %s" % unit)
        must |= set(names)
    hidden = HIDING.search((Path(domains) / "director" / "director.llp").read_text())
    if not hidden or not hidden.group(1).split():
        raise SystemExit("built_on: the director hides nothing of her ontology: it is not the car's")
    return must, set(hidden.group(1).split())


def has(image):
    """The names of the rules the image's director has."""
    side = json.loads((Path(image) / "members" / "director" / "sidecar.json").read_text())
    return {r["name"] if isinstance(r, dict) else r for r in side["rules"]}


def verdict(must, never, rules):
    """What is wrong, as sentences; none when the image is built on the car's director."""
    out = []
    if must - rules:
        out.append("its director lacks the car's rules: " + " ".join(sorted(must - rules)))
    if never & rules:
        out.append("its director has rules the car's hides: " + " ".join(sorted(never & rules)))
    return out


def main(argv):
    if len(argv) != 3:
        print(__doc__, file=sys.stderr)
        return 2
    must, never = expected(argv[0], argv[1])
    wrong = verdict(must, never, has(argv[2]))
    for w in wrong:
        print("built_on: %s: %s" % (argv[2], w), file=sys.stderr)
    if not wrong:
        print("built_on: the car's director (%d of its rules there, %d hidden ones absent)" % (len(must), len(never)))
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
