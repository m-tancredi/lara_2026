"""Bonus: CFG Parser con NLTK."""

from nltk import CFG
from nltk.parse import RecursiveDescentParser

GRAMMAR = CFG.fromstring("""
    S -> AFFIRMATIVE | NEGATIVE | FACTUAL | YEAR | NAME
    AFFIRMATIVE -> 'yes' | 'yeah' | 'correct' | 'true' | 'right'
    NEGATIVE -> 'no' | 'nope' | 'wrong' | 'false' | 'never'
    FACTUAL -> DET NOUN | NOUN | ADJ NOUN | NAME
    YEAR -> NUM
    NAME -> PROPN | PROPN PROPN | TITLE PROPN
    DET -> 'the' | 'a' | 'an'
    NOUN -> 'scion' | 'dagger' | 'pistols' | 'tea' | 'peru' | 'egypt' | 'tibet'
    ADJ -> 'dual' | 'british' | 'brown'
    PROPN -> 'lara' | 'croft' | 'winston' | 'natla' | 'bartoli' | 'surrey'
    TITLE -> 'lord' | 'lady' | 'dr'
    NUM -> '1968' | '1996' | '1984' | '175' | '16' | '6' | '5' | '2'
""")

parser = RecursiveDescentParser(GRAMMAR)


def analizza_con_cfg(testo, valore_atteso):
    tokens = testo.lower().split()
    try:
        trees = list(parser.parse(tokens))
        if trees:
            tree = trees[0]
            if tree.label() == "S" and len(tree) > 0:
                child = tree[0].label()
                if child == "AFFIRMATIVE":
                    return valore_atteso is True
                elif child == "NEGATIVE":
                    return valore_atteso is False
                elif child == "YEAR":
                    return int(tree.leaves()[0]) == valore_atteso
                elif child in ["NAME", "FACTUAL"]:
                    return str(valore_atteso).lower() in " ".join(tree.leaves())
    except ValueError:
        pass
    return str(valore_atteso).lower() in testo.lower()
