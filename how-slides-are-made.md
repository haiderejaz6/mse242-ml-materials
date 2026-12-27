# How the slides are made

The slides are Python programs. [Manim](https://www.manim.community) draws the animations,
[manim-slides](https://manim-slides.eertmans.be) splits them into clicks, and the result is one HTML file that opens in any
browser without internet.

Some lectures (10, 12, 14, 15, 16, 18, 22 and 24) are *concept explainers*: the code shown on a slide really runs while the
slides are being built, so the output on the slide is what Python printed.

Each week has a "slide code" page with the code of its two lectures, for example [week 8](lectures/week08/slide_code.md).
The helpers they share are on the [shared code](lectures/manim/shared_code.md) page.

## Set up a Mac, once

Open the Terminal app and install [Homebrew](https://brew.sh) if `brew --version` finds nothing. Then paste these blocks one at
a time.

Tools and fonts:

```bash
brew install git python@3.12 cairo pkg-config
brew install --cask font-inter font-jetbrains-mono font-dejavu
```

Use Python 3.12. The Python that comes with macOS is too old, and on the newest versions some of the packages fail to install.
Without the fonts the slides still build, but text comes out in another font and may not fit.

The course files, and the Python packages in their own environment:

```bash
cd ~/Documents
git clone https://github.com/haiderejaz6/mse242-ml-materials
cd mse242-ml-materials/lectures/manim
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The last step downloads a few hundred megabytes. On a Mac with an Intel processor it stops at `torch`, which no longer supports
those. Delete the `torch` line from `requirements.txt` and run it again: only lectures 22 and 24 need it.

## Build your first deck

`example_explainer.py` is a small starter deck that needs no data. Build it to check the setup:

```bash
./build_deck.sh example_explainer.py Example Example
open out/Example.html
```

The three words after the script are the file, the name for the finished deck, and the class inside the file. It takes about a
minute. Step through with the right arrow, press `F` for full screen and `S` for the speaker notes.

## Change a lecture and render it

Every time you open a new Terminal window, start with:

```bash
cd ~/Documents/mse242-ml-materials/lectures/manim
source .venv/bin/activate
```

1. **Find the code.** `python slide_source.py 15` prints the file for lecture 15, the deck name and its scenes.
2. **Edit the file** in any text editor. In `l15_explainer.py`, find `RandomForestRegressor(100, max_features=0.33,` and
   change 100 trees to 10.
3. **Take a quick look.** The draft is small and slightly jerky, but takes about half the time:

   ```bash
   ./build_deck.sh --draft 15
   open out/L15_Leakage.html
   ```

   The forest's error on the slide goes from 0.46 to 0.49 eV. You did not type that number anywhere.
4. **Check the words around it.** Titles, questions and speaker notes are ordinary text and do not update themselves. Search the
   file for the old number.
5. **Build the final version** with `./build_deck.sh 15`. It takes about four minutes.

The number is all you need for any of the 30 lectures. The first build of lecture 10, 12, 15, 18, 22 or 24 also downloads the
band gap data and turns it into features, and lectures 14 and 16 download the steels data.

## Write your own

Copy the starter deck, rename the class, and change it:

```bash
cp example_explainer.py my_explainer.py
./build_deck.sh --draft my_explainer.py My_deck MyClass
```

These are the pieces:

| To make | Write |
|---|---|
| The title slide | `self.title("First line", "second line", lecture, week)` |
| A few sentences | `self.concept("Title", ["sentence", "sentence"])` |
| Code, a click, then its output | `self.chunk('''code''')` |
| The same, with a question first | `self.chunk('''code''', kind="predict", prompt="Your question")` |
| A picture above the code | add `visual=function_that_returns_a_picture` |
| Words only the presenter sees | add `notes="..."`, and `answer_notes="..."` for after the click |
| The last slide | `self.closing(["point", "point", "point"], "worksheet topic", "next lecture")` |

This is the whole starter deck:

```{shared-code} example_explainer.py
```

## Put a changed deck on this site

Remove the speaker notes first, because they are for the presenter. This also copies the deck to the folder the site uses:

```bash
python strip_notes.py out/L15_Leakage.html ../../_extra/slides/L15_Leakage.html
```

Then send both the deck and its code to GitHub:

```bash
git add l15_explainer.py ../../_extra/slides/L15_Leakage.html
git commit -m "Lecture 15: use 10 trees"
git pull --rebase --autostash
git push
```

The first push asks you to sign in. GitHub does not accept your account password there, so run `brew install gh` and
`gh auth login` once and follow the questions, or use the [GitHub Desktop](https://desktop.github.com) app instead of these four
commands. The site rebuilds itself a few minutes after the push, and the code pages here update with it.

## If something goes wrong

| What you see | What to do |
|---|---|
| `command not found: manim-slides` or `python` | Run `source .venv/bin/activate` in `lectures/manim` |
| `pip install` fails on `pycairo` | Run `brew install cairo pkg-config`, then `pip install` again |
| `pip install` fails on `av` | The environment has the wrong Python. Delete the `.venv` folder and make it again with `python3.12` |
| `FAILED. Full log: ...` | The lines above it show the error, usually a missing bracket or comma in the edited file |
| `LAYOUT OVERFLOW` | Something runs off that slide. Shorten the text or the code |
| A red "Error" box on a slide | The code in that `chunk` failed, and the box shows why |
| The build stops at the last step | It needs internet to fetch the slide viewer. The finished file does not |
| The data does not download | Use the copies below |

```bash
base=https://raw.githubusercontent.com/MasterAI-EAM/Darwin/main/dataset
curl -o gap.csv $base/matbench_expt_gap/matbench_expt_gap.csv
curl -o steels.csv $base/matbench_steels/matbench_steels.csv
export GAP_CSV=$PWD/gap.csv STEELS_CSV=$PWD/steels.csv
```

Run the `export` line again in each new Terminal window.
