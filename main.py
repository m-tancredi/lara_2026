"""Main: Dialogue System 'Lara is Hiring'"""

import sys
from dialogue_manager import (
    reset_frame, get_prossima_domanda, seleziona_tipo_domanda,
    get_valore_proposta, get_opzioni_lista, marca_domanda_fatta,
    registra_risposta, valuta_fattuale, valuta_proposta, valuta_lista,
    valuta_multi_answer, get_multi_answer_info, get_giudizio_finale
)
from nlg import (
    genera_saluto, genera_domanda, genera_domanda_proposta,
    genera_domanda_lista, genera_domanda_multi,
    genera_feedback_ok, genera_feedback_no, genera_feedback_multi, genera_conclusione
)
from knowledge_base import LARA_FACTS, MAX_QUESTIONS

# Modalità
USE_SPEECH = "--speech" in sys.argv
USE_CFG = "--cfg" in sys.argv
USE_HINT = "--hint" in sys.argv

# Import opzionali
if USE_SPEECH:
    try:
        from speech import parla, ascolta
    except ImportError:
        USE_SPEECH = False

if USE_CFG:
    try:
        from cfg_parser import analizza_con_cfg
    except ImportError:
        USE_CFG = False


def lara(msg):
    print(f"\n🏺 Lara: {msg}")
    if USE_SPEECH:
        parla(msg)


def get_input():
    return ascolta() if USE_SPEECH else input("\n👤 You: ").strip()


def mostra_hint(valore):
    if isinstance(valore, list):
        print(f"💡 HINT: {', '.join(str(v) for v in valore)}")
    elif isinstance(valore, bool):
        print(f"💡 HINT: {'Yes' if valore else 'No'}")
    else:
        print(f"💡 HINT: {valore}")


def main():
    print("\n" + "=" * 50)
    print("    🔫 LARA IS HIRING - Dialogue System 🔫")
    print("=" * 50)
    
    modes = [m for m, f in [("🎤 Speech", USE_SPEECH), ("📖 CFG", USE_CFG), ("💡 Hint", USE_HINT)] if f]
    if modes:
        print(f"Mode: {', '.join(modes)}")
    
    print(f"\nAnswer {MAX_QUESTIONS} questions. Need 5 correct to pass.")
    print("Type 'quit' to exit.\n" + "-" * 50)
    
    reset_frame()
    lara(genera_saluto())
    
    for num in range(1, MAX_QUESTIONS + 1):
        chiave = get_prossima_domanda()
        if not chiave:
            break
        
        print(f"\n--- Question {num}/{MAX_QUESTIONS} ---")
        
        tipo = seleziona_tipo_domanda(chiave)
        valore = LARA_FACTS[chiave]["value"]
        
        if USE_HINT:
            mostra_hint(valore)
        
        # Gestisci domanda per tipo
        if tipo == "factual":
            lara(genera_domanda(chiave))
            risposta = get_input()
            corretta = analizza_con_cfg(risposta, valore) if USE_CFG else valuta_fattuale(chiave, risposta)
            feedback = genera_feedback_ok() if corretta else genera_feedback_no(valore)
            
        elif tipo in ["proposal_true", "proposal_false"]:
            val_prop, attesa = get_valore_proposta(chiave, tipo == "proposal_true")
            lara(genera_domanda_proposta(chiave, val_prop))
            risposta = get_input()
            corretta = analizza_con_cfg(risposta, attesa) if USE_CFG else valuta_proposta(risposta, attesa)
            valore = "Yes" if attesa else f"No ({valore})"
            feedback = genera_feedback_ok() if corretta else genera_feedback_no(valore)
            
        elif tipo == "list":
            val, alt = get_opzioni_lista(chiave)
            domanda, opzioni, idx = genera_domanda_lista(chiave, val, alt)
            lara(domanda)
            risposta = get_input()
            corretta = valuta_lista(risposta, opzioni, idx)
            valore = opzioni[idx]
            feedback = genera_feedback_ok() if corretta else genera_feedback_no(valore)
            
        elif tipo == "multi_answer":
            valori_attesi, min_richiesti = get_multi_answer_info(chiave)
            lara(genera_domanda_multi(chiave, min_richiesti))
            risposta = get_input()
            corretta, trovati, _ = valuta_multi_answer(chiave, risposta)
            feedback = genera_feedback_multi(corretta, trovati, valori_attesi, min_richiesti)
        
        if risposta.lower() in ["quit", "exit", "q"]:
            lara("Coward. Goodbye.")
            return
        
        marca_domanda_fatta(chiave)
        registra_risposta(chiave, risposta, corretta, tipo)
        lara(feedback)
    
    # Conclusione
    print("\n" + "=" * 50)
    assunto, punteggio, perc = get_giudizio_finale()
    lara(genera_conclusione(assunto, punteggio, perc))
    print("🎉 HIRED!" if assunto else "😢 Rejected.")


if __name__ == "__main__":
    if "--help" in sys.argv:
        print("""
Lara is Hiring - Dialogue System

Usage: python main.py [options]

Options:
  --speech   Enable Speech Recognition and Text-to-Speech
  --cfg      Use CFG parser (NLTK) instead of SpaCy for NLU
  --hint     Show correct answers before each question
  --help     Show this help message
""")
    else:
        main()
