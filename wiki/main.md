# 🎮 main.py - Entry Point

Il modulo principale che orchestra l'intero sistema di dialogo.

---

## 📋 Variabili Globali

### `USE_SPEECH`
```python
USE_SPEECH = "--speech" in sys.argv
```
**Tipo**: `bool`  
**Descrizione**: Flag che abilita Speech Recognition e Text-to-Speech.  
**Attivazione**: `python main.py --speech`

---

### `USE_CFG`
```python
USE_CFG = "--cfg" in sys.argv
```
**Tipo**: `bool`  
**Descrizione**: Flag che abilita il parser CFG (NLTK) invece di SpaCy.  
**Attivazione**: `python main.py --cfg`

---

### `USE_HINT`
```python
USE_HINT = "--hint" in sys.argv
```
**Tipo**: `bool`  
**Descrizione**: Flag che mostra la risposta corretta prima di ogni domanda.  
**Attivazione**: `python main.py --hint`

---

## 📖 Funzioni

---

### `lara(msg)`

Fa "parlare" Lara Croft.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `msg` | `str` | Il messaggio da pronunciare |

**Comportamento**:
1. Stampa il messaggio con emoji: `🏺 Lara: {msg}`
2. Se `USE_SPEECH=True`, chiama `parla(msg)` per TTS

**Esempio**:
```python
lara("I am Lara Croft.")
# Output: 
# 🏺 Lara: I am Lara Croft.
# (+ voce se --speech)
```

---

### `get_input()`

Acquisisce l'input dell'utente.

**Ritorna**: `str` - La risposta dell'utente

**Comportamento**:
- Se `USE_SPEECH=True`: chiama `ascolta()` (microfono)
- Altrimenti: usa `input()` standard

**Esempio**:
```python
risposta = get_input()
# USE_SPEECH=False: "👤 You: " + input da tastiera
# USE_SPEECH=True:  "🎤 Listening..." + riconoscimento vocale
```

---

### `mostra_hint(valore)`

Mostra la risposta corretta (modalità debug/hint).

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `valore` | `any` | Il valore corretto della risposta |

**Comportamento per tipo**:
| Tipo `valore` | Output |
|---------------|--------|
| `list` | `💡 HINT: item1, item2, item3` |
| `bool` True | `💡 HINT: Yes` |
| `bool` False | `💡 HINT: No` |
| altro | `💡 HINT: {valore}` |

**Esempio**:
```python
mostra_hint(1968)
# Output: 💡 HINT: 1968

mostra_hint(["climbing", "shooting", "swimming"])
# Output: 💡 HINT: climbing, shooting, swimming

mostra_hint(True)
# Output: 💡 HINT: Yes
```

---

### `main()`

Funzione principale che esegue il dialogo completo.

**Flusso di Esecuzione**:

```
┌──────────────────────────────────────┐
│           INIZIALIZZAZIONE           │
│  • Stampa header                     │
│  • reset_frame()                     │
│  • lara(genera_saluto())             │
└──────────────────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────┐
│         LOOP DOMANDE (1-8)           │
│  Per ogni domanda:                   │
│  1. get_prossima_domanda()           │
│  2. seleziona_tipo_domanda()         │
│  3. mostra_hint() se --hint          │
│  4. Gestisci per tipo domanda        │
│  5. Verifica "quit"                  │
│  6. marca_domanda_fatta()            │
│  7. registra_risposta()              │
│  8. lara(feedback)                   │
└──────────────────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────┐
│            CONCLUSIONE               │
│  • get_giudizio_finale()             │
│  • lara(genera_conclusione())        │
│  • Stampa "HIRED!" o "Rejected"      │
└──────────────────────────────────────┘
```

**Gestione Tipi Domanda**:

#### Tipo: `factual`
```python
lara(genera_domanda(chiave))
risposta = get_input()
corretta = valuta_fattuale(chiave, risposta)
# o analizza_con_cfg(risposta, valore) se USE_CFG
feedback = genera_feedback_ok() if corretta else genera_feedback_no(valore)
```

#### Tipo: `proposal_true` / `proposal_false`
```python
val_prop, attesa = get_valore_proposta(chiave, tipo == "proposal_true")
lara(genera_domanda_proposta(chiave, val_prop))
risposta = get_input()
corretta = valuta_proposta(risposta, attesa)
# attesa = True se proposal_true, False se proposal_false
valore = "Yes" if attesa else f"No ({valore})"
```

#### Tipo: `list`
```python
val, alt = get_opzioni_lista(chiave)
domanda, opzioni, idx = genera_domanda_lista(chiave, val, alt)
lara(domanda)
risposta = get_input()
corretta = valuta_lista(risposta, opzioni, idx)
```

#### Tipo: `multi_answer`
```python
valori_attesi, min_richiesti = get_multi_answer_info(chiave)
lara(genera_domanda_multi(chiave, min_richiesti))
risposta = get_input()
corretta, trovati, _ = valuta_multi_answer(chiave, risposta)
feedback = genera_feedback_multi(corretta, trovati, valori_attesi, min_richiesti)
```

---

## 🔧 Entry Point

```python
if __name__ == "__main__":
    if "--help" in sys.argv:
        # Mostra help
    else:
        main()
```

**Opzioni CLI**:
| Flag | Descrizione |
|------|-------------|
| `--speech` | Abilita TTS e Speech Recognition |
| `--cfg` | Usa parser CFG invece di SpaCy |
| `--hint` | Mostra risposte corrette |
| `--help` | Mostra messaggio di aiuto |

---

## 📊 Esempio Sessione Completa

```
==================================================
    🔫 LARA IS HIRING - Dialogue System 🔫
==================================================

Answer 8 questions. Need 5 correct to pass.
Type 'quit' to exit.
--------------------------------------------------

🏺 Lara: I am Lara Croft. I need a new assistant. I will test your knowledge. Let us begin.

--- Question 1/8 ---

🏺 Lara: When was I born?

👤 You: 1968

🏺 Lara: That is correct. Impressive!

--- Question 2/8 ---

🏺 Lara: Was Winston my butler?

👤 You: yes

🏺 Lara: That is correct. Well done.

[... altre domande ...]

==================================================

🏺 Lara: Score: 6/8 (75%). You are hired. Welcome to the team!
🎉 HIRED!
```

