# 🏺 Lara is Hiring - Wiki

Benvenuto nella wiki del progetto **"Lara is Hiring"**, un sistema di dialogo task-based in cui Lara Croft interroga l'utente sulla sua storia per decidere se può diventare il suo assistente.

---

## 📋 Panoramica del Sistema

```
┌─────────────────────────────────────────────────────────────┐
│                         main.py                             │
│                    (Orchestratore)                          │
└─────────────────────────────────────────────────────────────┘
        │               │                │               │
        ▼               ▼                ▼               ▼
┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│   nlu.py    │ │dialogue_    │ │   nlg.py    │ │knowledge_   │
│   (SpaCy)   │ │manager.py   │ │ (SimpleNLG) │ │base.py      │
│   Analisi   │ │   Frame     │ │ Generazione │ │   Fatti     │
└─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘
```

---

## 🚀 Quick Start

```bash
# Installazione
pip install spacy simplenlg
python -m spacy download en_core_web_sm

# Esecuzione
python main.py              # Normale
python main.py --speech     # Con voce
python main.py --cfg        # Con CFG parser
python main.py --hint       # Mostra risposte
```

---

## 📁 Struttura del Progetto

| File | Descrizione |
|------|-------------|
| [main.py](main) | Entry point, orchestrazione dialogo |
| [dialogue_manager.py](dialogue-manager) | Gestione frame-based |
| [nlg.py](nlg) | Generazione linguaggio (SimpleNLG) |
| [nlu.py](nlu) | Comprensione linguaggio (SpaCy) |
| [knowledge_base.py](knowledge-base) | Base di conoscenza |
| [speech.py](speech) | 🎤 Speech Recognition + TTS |
| [cfg_parser.py](cfg-parser) | 📖 Parser CFG (NLTK) |

---

## 🔄 Flusso del Dialogo

1. **Inizializzazione**: `reset_frame()` azzera il frame
2. **Saluto**: `genera_saluto()` → "I am Lara Croft..."
3. **Loop domande** (8 iterazioni):
   - `get_prossima_domanda()` → seleziona fatto
   - `seleziona_tipo_domanda()` → factual/proposal/list/multi
   - `genera_domanda*()` → genera testo domanda
   - `get_input()` → acquisisce risposta
   - `valuta_*()` → verifica correttezza
   - `genera_feedback_*()` → genera feedback
   - `registra_risposta()` → aggiorna frame
4. **Conclusione**: `get_giudizio_finale()` → assunto/rifiutato

---

## 📊 Tipi di Domande

| Tipo | Descrizione | Esempio |
|------|-------------|---------|
| **factual** | Domanda aperta | "When was I born?" |
| **proposal_true** | Proposta vera | "Was I born in 1968?" |
| **proposal_false** | Proposta falsa | "Was I born in 1970?" |
| **list** | Scelta multipla | "A) 1968, B) 1970, C) 1972" |
| **multi_answer** | Elenco elementi | "Name at least 3 skills" |

---

## 🏆 Criteri di Valutazione

- **Domande totali**: 8
- **Soglia superamento**: 5 corrette (62.5%)
- **Multi-answer garantite**: Q3 e Q6

---

## 🛠️ Tecnologie

| Tecnologia | Uso |
|------------|-----|
| **SpaCy** | NLU - Dependency parsing, NER |
| **SimpleNLG** | NLG - Generazione frasi |
| **NLTK** | CFG parser alternativo |
| **pyttsx3** | Text-to-Speech |
| **SpeechRecognition** | Speech-to-Text |

---

## 📚 Documentazione Dettagliata

Naviga nella sidebar per la documentazione completa di ogni modulo con:
- 📖 Descrizione di ogni metodo
- 💻 Esempi di codice
- 📊 Parametri e valori di ritorno
- 🔗 Dipendenze tra moduli

