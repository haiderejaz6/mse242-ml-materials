"""Find a lecture's slide code, and make the copy shown on the course site.

The site copy leaves out the speaker notes, because they hold the answers.

    python slide_source.py 15          # file, deck name and scenes: what build_deck.sh needs
    python slide_source.py 15 --code   # the code as the site shows it
"""
import ast
import io
import pathlib
import re
import sys
import tokenize

HERE = pathlib.Path(__file__).resolve().parent
LECTURES = HERE.parent
# Where a note can be passed by position: method name -> argument index
NOTE_POSITION = {"title": 4, "wrap": 3, "ask": 4, "guess": 3, "concept": 2, "start_slide": 0, "fresh": 0}


# ------------------------------------------------------------ which file and scenes make a deck
def week(lecture):
    """Lectures 1-16 are weeks 1-8 and lectures 17-30 are weeks 10-16 (week 9 is the midterm)."""
    return (lecture + 1) // 2 + (lecture > 16)


def source_file(lecture):
    explainer = HERE / f"l{lecture:02d}_explainer.py"
    if explainer.exists():
        return explainer
    return HERE / ("early.py" if lecture <= 10 else f"w{week(lecture):02d}.py")


def defined(node):
    """Names a top-level statement creates or changes."""
    if isinstance(node, (ast.ClassDef, ast.FunctionDef)):
        return {node.name}
    if isinstance(node, (ast.Assign, ast.AugAssign, ast.AnnAssign)):
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
        out = set()
        for t in targets:
            while isinstance(t, (ast.Subscript, ast.Attribute)):
                t = t.value
            out |= {n.id for n in ast.walk(t) if isinstance(n, ast.Name)}
        return out
    return set()


def scenes(lecture):
    """Scene names in the order they are shown, which is their order in the file."""
    names = [n for node in ast.parse(source_file(lecture).read_text(encoding="utf-8")).body for n in defined(node)]
    return [n for n in names if n.startswith(f"L{lecture:02d}_")]


def deck_name(lecture):
    return next((LECTURES.parent / "_extra" / "slides").glob(f"L{lecture:02d}_*.html")).stem


# ------------------------------------------------------------ the copy without notes
def _arguments(src, call, offset):
    """(comma before it, start, end) for each argument of a call, as positions in src."""
    begin = offset(call.func.end_lineno, call.func.end_col_offset)
    text = src[begin:offset(call.end_lineno, call.end_col_offset)]
    starts = [0]
    for line in text.splitlines(keepends=True):
        starts.append(starts[-1] + len(line))
    depth, comma, start, out = 0, None, None, []
    for tok in tokenize.generate_tokens(io.StringIO(text).readline):
        pos = begin + starts[tok.start[0] - 1] + tok.start[1]
        if tok.type != tokenize.OP:
            continue
        if tok.string in "([{":
            depth += 1
            if depth == 1:
                start = pos + 1
        elif tok.string in ")]}":
            depth -= 1
            if depth == 0:
                out.append((comma, start, pos))
                break
        elif tok.string == "," and depth == 1:
            out.append((comma, start, pos))
            comma, start = pos, pos + 1
    return [a for a in out if src[a[1]:a[2]].strip()]


def without_notes(src):
    """The same code with every speaker note removed. Raises if a note would be left behind."""
    starts = [0]
    for line in src.splitlines(keepends=True):
        starts.append(starts[-1] + len(line))
    raw = src.splitlines()

    def offset(line, col):  # ast counts columns in bytes
        return starts[line - 1] + len(raw[line - 1].encode()[:col].decode())

    cuts, notes = [], []
    for call in (n for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Call)):
        values = [*call.args, *[k.value for k in call.keywords]]
        names = [*[None] * len(call.args), *[k.arg for k in call.keywords]]
        place = NOTE_POSITION.get(getattr(call.func, "attr", None))
        found = [i for i, name in enumerate(names)
                 if name in ("notes", "answer_notes") or (name is None and i == place)]
        if not found:
            continue
        spans = _arguments(src, call, offset)
        for i in found:
            notes += [n.value for n in ast.walk(values[i]) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
            comma, start, end = spans[i]
            if comma is not None:
                cuts.append((comma, end, ""))
            else:
                cuts.append((start, end, '""' if len(spans) > 1 else ""))
    for start, end, new in sorted(cuts, reverse=True):
        src = src[:start] + new + src[end:]
    ast.parse(src)
    left = [n for n in notes if len(n) > 25 and n in src]
    if left:
        raise ValueError(f"speaker note still in the code: {left[0][:60]!r}")
    return src


def excerpt(path, wanted):
    """The imports of a file, the named scenes, and whatever helpers and data those scenes use."""
    src = path.read_text(encoding="utf-8")
    rows, body = src.splitlines(), ast.parse(src).body
    always = [node for node in body if not defined(node)]  # imports, path setup
    need, size = {n.id for a in always for n in ast.walk(a) if isinstance(n, ast.Name)} | set(wanted), 0
    while len(need) != size:
        size = len(need)
        for node in body:
            if defined(node) & need:
                need |= {n.id for n in ast.walk(node) if isinstance(n, ast.Name)}
    out, last = [], 0
    for i, node in enumerate(body):
        first = min([node.lineno, *[d.lineno for d in getattr(node, "decorator_list", [])]])
        above = [r for r in rows[last:first - 1] if not re.match(r"# ?={5,}", r)]
        last = node.end_lineno
        names = defined(node)
        docstring = i == 0 and isinstance(node, ast.Expr)
        if not docstring and (not names or names & need):
            out += above + rows[first - 1:last]
    return re.sub(r"\n{4,}", "\n\n\n", "\n".join(out)).strip() + "\n"


def lecture_code(lecture):
    """[(path from the repository root, code)]: the lecture's own code, then the scenes it borrows."""
    path, names = source_file(lecture), scenes(lecture)
    explainer = path.name.endswith("_explainer.py")
    own = path.read_text(encoding="utf-8") if explainer else excerpt(path, names)
    parts, borrowed = [(path, own)], {}
    if explainer:
        for node in ast.parse(own).body:
            if isinstance(node, ast.ImportFrom) and re.fullmatch(r"w\d\d", node.module or ""):
                borrowed[HERE / f"{node.module}.py"] = [a.name for a in node.names]
    for wk, cls in re.findall(r"= reuse\(w(\d\d)c\.(\w+)", own):
        borrowed.setdefault(LECTURES / f"week{wk}" / f"w{wk}_concepts.py", []).append(cls)
    parts += [(p, excerpt(p, cls)) for p, cls in borrowed.items()]
    return [(p.relative_to(LECTURES.parent).as_posix(), without_notes(code)) for p, code in parts]


if __name__ == "__main__":
    number = int(sys.argv[1])
    if "--code" in sys.argv:
        for name, code in lecture_code(number):
            print(f"# ---- {name}\n{code}")
    else:
        print(source_file(number).name, deck_name(number), *scenes(number))
