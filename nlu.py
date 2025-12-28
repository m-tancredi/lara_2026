"""NLU: analisi risposte con SpaCy."""

import spacy
import re

nlp = spacy.load("en_core_web_sm")

# Normalizzazione varianti speech
NORM = {"speed boat": "speedboat", "ab neg": "ab negative", "martial art": "martial arts",
        "heckler koch": "heckler and koch", "heck lor and cook": "heckler and koch"}

AFFIRM = ["yes", "yeah", "yep", "correct", "right", "true", "absolutely", "sure", 
          "definitely", "of course", "it is", "it was", "i think so", "indeed"]
NEGATE = ["no", "nope", "nah", "wrong", "false", "never", "incorrect", "i don't think", "not really"]


def analizza_risposta(testo, tipo_domanda, valore_atteso):
    doc = nlp(testo.lower())
    return _analizza_yes_no(doc.text, valore_atteso) if tipo_domanda == "yes_no" else _analizza_fattuale(doc, testo, valore_atteso)


def _analizza_yes_no(testo, valore_atteso):
    testo = testo.lower().strip()
    aff = any(p in testo for p in AFFIRM)
    neg = any(p in testo for p in NEGATE) or any(x in testo for x in ["don't", "doesn't", "didn't"])
    
    if aff and neg: return valore_atteso is False
    if aff: return valore_atteso is True
    if neg: return valore_atteso is False
    return False


def _normalizza(testo):
    for k, v in NORM.items():
        testo = testo.replace(k, v)
    return testo


def _analizza_fattuale(doc, testo, valore_atteso):
    valore_str = str(valore_atteso).lower()
    testo_lower = _normalizza(testo.lower())
    
    if valore_str in testo_lower:
        return True
    
    # Match parziale
    parti = valore_str.split()
    if len(parti) > 1 and sum(1 for p in parti if p in testo_lower) >= len(parti) - 1:
        return True
    
    # Numeri
    if isinstance(valore_atteso, int) and str(valore_atteso) in re.findall(r'\d+', testo):
        return True
    
    # Entità/nomi
    if any(valore_str in ent.text.lower() for ent in doc.ents):
        return True
    if any(t.text.lower() in valore_str for t in doc if t.pos_ in ["PROPN", "NOUN"]):
        return True
    
    return False


def analizza_risposta_multipla(testo, valori_attesi):
    doc = nlp(testo.lower())
    trovati = []
    
    for valore in valori_attesi:
        valore_str = str(valore).lower()
        if valore_str in testo.lower():
            trovati.append(valore)
        elif any(p in testo.lower() for p in valore_str.split() if len(p) > 3):
            trovati.append(valore)
        elif any(t.text in valore_str and len(t.text) > 3 for t in doc):
            trovati.append(valore)
    
    return trovati
