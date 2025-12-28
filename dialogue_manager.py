"""Dialogue Manager: gestione frame-based del dialogo."""

import random
from knowledge_base import LARA_FACTS, PASS_THRESHOLD, MAX_QUESTIONS
from nlu import analizza_risposta, analizza_risposta_multipla

QUESTION_TYPES = ["factual", "proposal_true", "proposal_false", "list"]
frame = {"corrette": 0, "totali": 0, "storico": []}


def reset_frame():
    global frame
    frame = {"corrette": 0, "totali": 0, "storico": []}
    for k in LARA_FACTS:
        LARA_FACTS[k]["asked"] = False


def get_prossima_domanda():
    if frame["totali"] >= MAX_QUESTIONS:
        return None
    disponibili = [k for k, v in LARA_FACTS.items() if not v["asked"]]
    if not disponibili:
        return None
    # Forza multi_answer alle domande 3 e 6
    if frame["totali"] in [2, 5]:
        multi = [k for k in disponibili if LARA_FACTS[k]["question_type"] == "multi_answer"]
        if multi:
            return random.choice(multi)
    return random.choice(disponibili)


def seleziona_tipo_domanda(chiave):
    fatto = LARA_FACTS[chiave]
    if fatto["question_type"] == "multi_answer":
        return "multi_answer"
    if fatto["question_type"] == "yes_no" or not fatto.get("alternatives"):
        return "factual"
    return random.choice(QUESTION_TYPES)


def get_valore_proposta(chiave, proposta_vera):
    fatto = LARA_FACTS[chiave]
    if proposta_vera:
        return fatto["value"], True
    alt = fatto.get("alternatives", [])
    return (random.choice(alt), False) if alt else (fatto["value"], True)


def get_opzioni_lista(chiave):
    fatto = LARA_FACTS[chiave]
    return fatto["value"], fatto.get("alternatives", [])


def marca_domanda_fatta(chiave):
    LARA_FACTS[chiave]["asked"] = True


def registra_risposta(chiave, risposta, corretta, tipo="factual"):
    frame["totali"] += 1
    if corretta:
        frame["corrette"] += 1
    frame["storico"].append({"domanda": chiave, "tipo": tipo, "corretta": corretta})


def valuta_fattuale(chiave, risposta):
    f = LARA_FACTS[chiave]
    return analizza_risposta(risposta, f["question_type"], f["value"])


def valuta_proposta(risposta, attesa):
    return analizza_risposta(risposta, "yes_no", attesa)


def valuta_lista(risposta, opzioni, idx_corretto):
    r = risposta.strip().upper()
    if len(r) == 1 and r in "ABC":
        return (ord(r) - ord('A')) == idx_corretto
    return analizza_risposta(risposta, "factual", opzioni[idx_corretto])


def valuta_multi_answer(chiave, risposta):
    fatto = LARA_FACTS[chiave]
    min_richiesti = fatto.get("min_correct", 2)
    trovati = analizza_risposta_multipla(risposta, fatto["value"])
    return len(trovati) >= min_richiesti, trovati, min_richiesti


def get_multi_answer_info(chiave):
    fatto = LARA_FACTS[chiave]
    return fatto["value"], fatto.get("min_correct", 2)


def get_giudizio_finale():
    if frame["totali"] == 0:
        return False, "0/0", 0.0
    perc = (frame["corrette"] / frame["totali"]) * 100
    return frame["corrette"] >= PASS_THRESHOLD, f"{frame['corrette']}/{frame['totali']}", perc
