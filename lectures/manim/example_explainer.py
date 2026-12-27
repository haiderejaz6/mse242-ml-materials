"""A starter deck: copy this file, rename the class, and change it. It needs no data download."""
from explainer import *
from explainer import Explainer


class Example(Explainer):
    def construct(self):
        self.title("Density of an alloy", "from its composition", 0, 1, "Notes for the title slide.")

        # A text slide. <b>...</b> makes bold text.
        self.concept("1  Mix two metals", [
            "Brass is copper with some zinc.",
            "Can we get its density by <b>averaging</b> the two metals?",
        ], notes="Ask for a show of hands first.")

        # A code slide. Everything inside the quotes really runs, and what it prints goes on the slide.
        self.chunk('''
            cu, zn = 8.96, 7.14          # g/cm3
            x = 0.30                     # weight fraction of zinc
            mix = 1 / ((1 - x) / cu + x / zn)
            print(round(mix, 2), "g/cm3")
        ''', kind="predict", prompt="70% copper, 30% zinc by weight. Which metal is the answer closer to?",
            notes="Collect two guesses.",
            answer_notes="8.32 g/cm3, closer to copper.")

        # Later chunks remember earlier variables, like notebook cells. A picture can sit above the code.
        self.chunk('''
            measured = 8.53
            gap = 100 * (measured - mix) / measured
            print(f"{gap:.1f}% too low")
        ''', visual=lambda: hbars([("average", self.ns["mix"], BLUE, f"{self.ns['mix']:.2f}"),
                                   ("measured", 8.53, GREEN, "8.53")], unit=0.6),
            notes="Zinc atoms take up less room inside brass than in pure zinc.")

        self.closing(["An average gives a first guess", "A measurement shows how far off it is",
                      "The numbers on the slides came from the code"],
                     "none for this example", "your own deck")
