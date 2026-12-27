"""Two directives that put the slide code on the site, read from lectures/manim when the site is built.

    ```{lecture-code} 15        a lecture's scenes, without the speaker notes (they hold the answers)
    ```{shared-code} nets.py    a helper file, as it is
"""
import pathlib
import sys

from docutils import nodes
from docutils.parsers.rst import Directive

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANIM = ROOT / "lectures" / "manim"
sys.path.insert(0, str(MANIM))
import slide_source  # noqa: E402


class CodeDirective(Directive):
    required_arguments = 1

    def show(self, path, code):
        """A caption with the file name, then the code. Rebuild the page when the file changes."""
        self.state.document.settings.env.note_dependency(str(ROOT / path))
        block = nodes.literal_block(code, code, language="python", classes=["slide-code"])
        return [nodes.paragraph("", "", nodes.literal("", path)), block]


class LectureCode(CodeDirective):
    def run(self):
        out = []
        for path, code in slide_source.lecture_code(int(self.arguments[0])):
            out += self.show(path, code)
        return out


class SharedCode(CodeDirective):
    def run(self):
        path = MANIM / self.arguments[0]
        return self.show(path.relative_to(ROOT).as_posix(), path.read_text(encoding="utf-8"))


def setup(app):
    app.add_directive("lecture-code", LectureCode)
    app.add_directive("shared-code", SharedCode)
    return {"version": "1", "parallel_read_safe": True}
