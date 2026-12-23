"""Build the MSE-242 knowledge graph page.

    python knowledge_graph/build.py                      # student page for the site
    python knowledge_graph/build.py --notes N.json --out teacher.html

Reads topics.txt and related.txt, checks them, and writes
_extra/knowledge-graph/index.html plus the lecture table in knowledge-graph.md.
--notes adds a teacher file (ordering issues and extra links) that is not kept in this repository.
"""
import argparse
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
UNITS = {
    "u1": "Data and features",
    "u2": "Regression and validation",
    "u3": "Classification, trees, fair tests",
    "u4": "Unsupervised and images",
    "u5": "Neural networks",
    "u6": "Potentials and discovery",
    "bg": "Assumed background",
}


def rows(name):
    for line in (HERE / name).read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            yield [part.strip() for part in line.split("|")]


def load():
    lectures, nodes = {}, []
    for row in rows("topics.txt"):
        if row[0].startswith("@"):
            lec = row[0][1:]
            lectures[lec] = {"title": row[1], "unit": row[2], "week": row[3]}
            continue
        row += [""] * (5 - len(row))
        nodes.append({"id": row[0], "label": row[1], "summary": row[2], "lecture": lec,
                      "unit": lectures[lec]["unit"], "order": len(nodes),
                      "needs": [x.strip() for x in row[3].split(",") if x.strip()],
                      "worksheet": row[4]})
    related = [{"source": a, "label": label, "target": b} for a, label, b in rows("related.txt")]
    return lectures, nodes, related


def set_depths(nodes):
    """Depth = longest chain of prerequisites. Raises on unknown ids and cycles."""
    by_id = {n["id"]: n for n in nodes}
    if len(by_id) != len(nodes):
        raise SystemExit("duplicate topic id")
    state = {}

    def depth(i, trail=()):
        if i not in by_id:
            raise SystemExit(f"unknown topic {i} (needed by {trail[-1]})")
        if i in trail:
            raise SystemExit("cycle: " + " -> ".join(trail + (i,)))
        if i not in state:
            state[i] = max((1 + depth(p, trail + (i,)) for p in by_id[i]["needs"]), default=0)
        return state[i]

    for n in nodes:
        n["depth"] = depth(n["id"])
    return by_id


def lecture_table(lectures, nodes, by_id):
    def names(ids):
        return ", ".join(f"L{x}" for x in sorted(ids, key=int)) or "none"

    needs = {k: set() for k in lectures}
    for n in nodes:
        for p in n["needs"]:
            src = by_id[p]["lecture"]
            if src not in ("B", n["lecture"]):
                needs[n["lecture"]].add(src)
    out = ["| Lecture | Builds on | Leads to |", "|---|---|---|"]
    for k, lec in lectures.items():
        if k == "B":
            continue
        week = int(lec["week"].split()[1])
        later = {j for j in needs if k in needs[j]}
        out.append(f"| {k}. [{lec['title']}](lectures/week{week:02d}/index.md) | {names(needs[k])} | {names(later)} |")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--notes", type=pathlib.Path)
    ap.add_argument("--out", type=pathlib.Path)
    args = ap.parse_args()
    if args.notes and not args.out:
        ap.error("--notes needs --out, so that teacher notes never land in the site")

    lectures, nodes, related = load()
    issues = []
    if args.notes:
        notes = json.loads(args.notes.read_text(encoding="utf-8"))
        issues = notes["issues"]
        related += notes["related"]
        ids = {n["id"]: n for n in nodes}
        for a, b in notes["needs"]:
            ids[b]["needs"].append(a)
    by_id = set_depths(nodes)
    for link in related:
        for end in ("source", "target"):
            if link[end] not in by_id:
                raise SystemExit(f"unknown topic {link[end]} in related links")
    late = [(p, n["id"]) for n in nodes for p in n["needs"] if by_id[p]["order"] > n["order"]]
    if late and not args.notes:
        raise SystemExit(f"prerequisite taught after the topic that needs it: {late}")

    data = {"units": UNITS, "lectures": lectures, "nodes": nodes, "related": related, "issues": issues}
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    page = (HERE / "template.html").read_text(encoding="utf-8").replace("__DATA__", blob)
    out = args.out or ROOT / "_extra" / "knowledge-graph" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, encoding="utf-8")

    if not args.notes:
        md = ROOT / "knowledge-graph.md"
        text = re.sub(r"(<!-- table:start -->\n).*?(<!-- table:end -->)",
                      lambda m: m[1] + "\n" + lecture_table(lectures, nodes, by_id) + "\n\n" + m[2],
                      md.read_text(encoding="utf-8"), flags=re.S)
        md.write_text(text, encoding="utf-8")
    links = sum(len(n["needs"]) for n in nodes)
    print(f"{out}: {len(nodes)} topics, {links} prerequisite links, {len(related)} related, "
          f"{len(late)} backwards, deepest chain {max(n['depth'] for n in nodes)}")


if __name__ == "__main__":
    main()
