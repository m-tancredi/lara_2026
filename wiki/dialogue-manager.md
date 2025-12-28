# 🧠 dialogue_manager.py - Gestione Frame

Il Dialogue Manager implementa la logica **frame-based** per gestire lo stato del dialogo.

---

## 📋 Variabili Globali

### `QUESTION_TYPES`
```python
QUESTION_TYPES = ["factual", "proposal_true", "proposal_false", "list"]
```
**Tipo**: `list[str]`  
**Descrizione**: Lista dei tipi di domanda possibili per fatti non-multi_answer.

---

### `frame`
```python
frame = {"corrette": 0, "totali": 0, "storico": []}
```
**Tipo**: `dict`  
**Descrizione**: Il **frame** che mantiene lo stato della conversazione.

| Campo | Tipo | Descrizione |
|-------|------|-------------|
| `corrette` | `int` | Numero risposte corrette |
| `totali` | `int` | Numero totale domande poste |
| `storico` | `list[dict]` | Cronologia delle risposte |

**Struttura elemento storico**:
```python
{
    "domanda": "birth_year",    # Chiave del fatto
    "tipo": "factual",          # Tipo di domanda
    "corretta": True            # Esito
}
```

---

## 📖 Funzioni

---

### `reset_frame()`

Resetta il frame e i flag "asked" nella Knowledge Base.

**Parametri**: Nessuno  
**Ritorna**: Nessuno (modifica globali)

**Comportamento**:
1. Azzera `frame["corrette"]` e `frame["totali"]`
2. Svuota `frame["storico"]`
3. Imposta `asked=False` per tutti i fatti in `LARA_FACTS`

**Esempio**:
```python
# Prima
frame = {"corrette": 5, "totali": 8, "storico": [...]}
LARA_FACTS["birth_year"]["asked"] = True

reset_frame()

# Dopo
frame = {"corrette": 0, "totali": 0, "storico": []}
LARA_FACTS["birth_year"]["asked"] = False
```

**Quando usare**: All'inizio di ogni nuova sessione di dialogo.

---

### `get_prossima_domanda()`

Seleziona la prossima domanda da porre.

**Parametri**: Nessuno  
**Ritorna**: `str | None` - Chiave del fatto, o `None` se terminato

**Algoritmo**:
```
1. Se frame["totali"] >= MAX_QUESTIONS → return None
2. Filtra fatti con asked=False → disponibili
3. Se disponibili vuoto → return None
4. Se domanda 3 o 6 (indice 2 o 5):
   - Cerca fatti multi_answer tra disponibili
   - Se esistono, scegline uno random
5. Altrimenti: scegli random tra disponibili
```

**Esempio**:
```python
# Prima sessione, nessuna domanda fatta
chiave = get_prossima_domanda()
print(chiave)  # "birth_year" (o altro random)

# Dopo 8 domande
frame["totali"] = 8
chiave = get_prossima_domanda()
print(chiave)  # None
```

**Nota**: Le domande 3 e 6 sono **garantite** multi_answer (se disponibili).

---

### `seleziona_tipo_domanda(chiave)`

Determina il tipo di domanda da usare per un fatto.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `chiave` | `str` | Chiave del fatto nella KB |

**Ritorna**: `str` - Tipo di domanda

**Algoritmo**:
```
1. Se fact.question_type == "multi_answer" → "multi_answer"
2. Se fact.question_type == "yes_no" → "factual"
3. Se fact.alternatives è vuoto → "factual"
4. Altrimenti → random tra QUESTION_TYPES
```

**Esempio**:
```python
# Fatto multi_answer
seleziona_tipo_domanda("lara_skills")
# → "multi_answer"

# Fatto yes_no (senza alternative valide)
seleziona_tipo_domanda("mansion_has_pool")
# → "factual"

# Fatto factual con alternative
seleziona_tipo_domanda("birth_year")
# → "factual" | "proposal_true" | "proposal_false" | "list" (random)
```

---

### `get_valore_proposta(chiave, proposta_vera)`

Ottiene il valore da proporre in una domanda proposal.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `chiave` | `str` | Chiave del fatto |
| `proposta_vera` | `bool` | Se proporre il valore corretto |

**Ritorna**: `tuple[any, bool]` - (valore_proposto, risposta_attesa)

**Comportamento**:
| `proposta_vera` | Ritorna |
|-----------------|---------|
| `True` | `(fatto["value"], True)` |
| `False` | `(random.choice(alternatives), False)` |

**Esempio**:
```python
# Proposta vera
val, attesa = get_valore_proposta("birth_year", True)
print(val, attesa)  # 1968, True

# Proposta falsa
val, attesa = get_valore_proposta("birth_year", False)
print(val, attesa)  # 1970, False (o altra alternativa)
```

---

### `get_opzioni_lista(chiave)`

Ottiene valore corretto e alternative per domanda a lista.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `chiave` | `str` | Chiave del fatto |

**Ritorna**: `tuple[any, list]` - (valore_corretto, alternative)

**Esempio**:
```python
valore, alt = get_opzioni_lista("birth_year")
print(valore)  # 1968
print(alt)     # [1965, 1970, 1972]
```

---

### `marca_domanda_fatta(chiave)`

Segna un fatto come già chiesto.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `chiave` | `str` | Chiave del fatto |

**Ritorna**: Nessuno

**Esempio**:
```python
print(LARA_FACTS["birth_year"]["asked"])  # False
marca_domanda_fatta("birth_year")
print(LARA_FACTS["birth_year"]["asked"])  # True
```

---

### `registra_risposta(chiave, risposta, corretta, tipo="factual")`

Registra una risposta nel frame.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `chiave` | `str` | Chiave del fatto |
| `risposta` | `str` | Testo risposta utente |
| `corretta` | `bool` | Se la risposta è corretta |
| `tipo` | `str` | Tipo di domanda (default: "factual") |

**Ritorna**: Nessuno

**Comportamento**:
1. Incrementa `frame["totali"]`
2. Se `corretta=True`: incrementa `frame["corrette"]`
3. Aggiunge entry a `frame["storico"]`

**Esempio**:
```python
registra_risposta("birth_year", "1968", True, "factual")

print(frame)
# {
#     "corrette": 1,
#     "totali": 1,
#     "storico": [{"domanda": "birth_year", "tipo": "factual", "corretta": True}]
# }
```

---

### `valuta_fattuale(chiave, risposta)`

Valuta una risposta a domanda fattuale.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `chiave` | `str` | Chiave del fatto |
| `risposta` | `str` | Testo risposta utente |

**Ritorna**: `bool` - Se la risposta è corretta

**Delega a**: `nlu.analizza_risposta(risposta, question_type, value)`

**Esempio**:
```python
valuta_fattuale("birth_year", "1968")  # True
valuta_fattuale("birth_year", "nineteen sixty-eight")  # True
valuta_fattuale("birth_year", "1970")  # False
```

---

### `valuta_proposta(risposta, attesa)`

Valuta una risposta a domanda proposal (yes/no).

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `risposta` | `str` | Testo risposta utente |
| `attesa` | `bool` | Risposta attesa (True=sì, False=no) |

**Ritorna**: `bool` - Se la risposta è corretta

**Esempio**:
```python
# Domanda: "Was I born in 1968?" (proposta vera, attesa=True)
valuta_proposta("yes", True)    # True
valuta_proposta("no", True)     # False

# Domanda: "Was I born in 1970?" (proposta falsa, attesa=False)
valuta_proposta("no", False)    # True
valuta_proposta("yes", False)   # False
```

---

### `valuta_lista(risposta, opzioni, idx_corretto)`

Valuta una risposta a domanda a scelta multipla.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `risposta` | `str` | Testo risposta utente |
| `opzioni` | `list` | Lista opzioni [A, B, C] |
| `idx_corretto` | `int` | Indice risposta corretta (0-2) |

**Ritorna**: `bool` - Se la risposta è corretta

**Comportamento**:
1. Se risposta è singola lettera (A/B/C): confronta con indice
2. Altrimenti: usa NLU per matching testuale

**Esempio**:
```python
opzioni = [1968, 1970, 1965]  # idx_corretto = 0

valuta_lista("A", opzioni, 0)      # True (A → indice 0)
valuta_lista("B", opzioni, 0)      # False (B → indice 1)
valuta_lista("1968", opzioni, 0)   # True (match testuale)
```

---

### `valuta_multi_answer(chiave, risposta)`

Valuta una risposta multi_answer.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `chiave` | `str` | Chiave del fatto |
| `risposta` | `str` | Testo risposta utente |

**Ritorna**: `tuple[bool, list, int]` - (corretta, elementi_trovati, min_richiesti)

**Delega a**: `nlu.analizza_risposta_multipla(risposta, valori_attesi)`

**Esempio**:
```python
# lara_skills: ["climbing", "shooting", "swimming", ...], min_correct=3
risposta = "climbing, shooting and swimming"
corretta, trovati, min_req = valuta_multi_answer("lara_skills", risposta)

print(corretta)  # True
print(trovati)   # ["climbing", "shooting", "swimming"]
print(min_req)   # 3
```

---

### `get_multi_answer_info(chiave)`

Ottiene info per domanda multi_answer.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `chiave` | `str` | Chiave del fatto |

**Ritorna**: `tuple[list, int]` - (valori_attesi, min_richiesti)

**Esempio**:
```python
valori, minimo = get_multi_answer_info("lara_skills")
print(valori)  # ["climbing", "shooting", "swimming", "archaeology", "martial arts"]
print(minimo)  # 3
```

---

### `get_giudizio_finale()`

Calcola il giudizio finale della sessione.

**Parametri**: Nessuno  
**Ritorna**: `tuple[bool, str, float]` - (assunto, punteggio_str, percentuale)

**Comportamento**:
- `assunto = corrette >= PASS_THRESHOLD` (default: 5)
- `punteggio_str = "{corrette}/{totali}"`
- `percentuale = (corrette / totali) * 100`

**Esempio**:
```python
frame = {"corrette": 6, "totali": 8, "storico": [...]}

assunto, punteggio, perc = get_giudizio_finale()
print(assunto)    # True (6 >= 5)
print(punteggio)  # "6/8"
print(perc)       # 75.0
```

---

## 📊 Diagramma del Frame

```
┌────────────────────────────────────────────────────────────┐
│                         FRAME                              │
├──────────────┬──────────────┬──────────────────────────────┤
│   corrette   │    totali    │           storico            │
│      6       │      8       │ [                            │
│              │              │   {domanda, tipo, corretta}, │
│              │              │   {domanda, tipo, corretta}, │
│              │              │   ...                        │
│              │              │ ]                            │
└──────────────┴──────────────┴──────────────────────────────┘
```

