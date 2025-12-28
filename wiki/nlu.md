# 🔍 nlu.py - Natural Language Understanding

Il modulo NLU utilizza **SpaCy** per analizzare e comprendere le risposte dell'utente.

---

## 📋 Inizializzazione SpaCy

```python
import spacy
nlp = spacy.load("en_core_web_sm")
```

**Modello**: `en_core_web_sm` (inglese small)  
**Componenti usati**:
- Tokenizzazione
- POS Tagging
- Named Entity Recognition (NER)

---

## 📋 Costanti

### `NORM` - Normalizzazioni Speech

Mappa varianti speech recognition → forma canonica.

```python
NORM = {
    "speed boat": "speedboat",
    "ab neg": "ab negative",
    "martial art": "martial arts",
    "heckler koch": "heckler and koch",
    "heck lor and cook": "heckler and koch"
}
```

**Uso**: Il riconoscimento vocale spesso trascrive parole composte in modo errato.

---

### `AFFIRM` - Pattern Affermativi

```python
AFFIRM = [
    "yes", "yeah", "yep",
    "correct", "right", "true",
    "absolutely", "sure", "definitely",
    "of course", "it is", "it was",
    "i think so", "indeed"
]
```

---

### `NEGATE` - Pattern Negativi

```python
NEGATE = [
    "no", "nope", "nah",
    "wrong", "false", "never",
    "incorrect", "i don't think",
    "not really"
]
```

---

## 📖 Funzioni

---

### `analizza_risposta(testo, tipo_domanda, valore_atteso)`

Funzione principale per analizzare una risposta.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `testo` | `str` | Risposta dell'utente |
| `tipo_domanda` | `str` | "yes_no" o "factual" |
| `valore_atteso` | `any` | Valore corretto |

**Ritorna**: `bool` - Se la risposta è corretta

**Comportamento**:
```python
doc = nlp(testo.lower())
if tipo_domanda == "yes_no":
    return _analizza_yes_no(doc.text, valore_atteso)
else:
    return _analizza_fattuale(doc, testo, valore_atteso)
```

**Esempi**:
```python
# Yes/No
analizza_risposta("yes", "yes_no", True)   # True
analizza_risposta("no", "yes_no", True)    # False

# Factual
analizza_risposta("1968", "factual", 1968)          # True
analizza_risposta("Winston", "factual", "Winston")  # True
```

---

### `_analizza_yes_no(testo, valore_atteso)` (Private)

Analizza risposte yes/no.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `testo` | `str` | Risposta normalizzata |
| `valore_atteso` | `bool` | True se ci si aspetta "sì" |

**Ritorna**: `bool` - Se la risposta corrisponde all'attesa

**Algoritmo**:
```
1. Cerca pattern affermativi in AFFIRM
2. Cerca pattern negativi in NEGATE
3. Cerca contrazioni negative: don't, doesn't, didn't

Logica:
- Se aff AND neg → l'utente ha detto qualcosa come "no, it's not" → valore_atteso is False
- Se solo aff → valore_atteso is True
- Se solo neg → valore_atteso is False
- Altrimenti → False (non riconosciuto)
```

**Tabella di verità**:

| Risposta | aff | neg | Ritorna se attesa=True | Ritorna se attesa=False |
|----------|-----|-----|------------------------|-------------------------|
| "yes" | ✓ | ✗ | True | False |
| "no" | ✗ | ✓ | False | True |
| "yes it is" | ✓ | ✗ | True | False |
| "no it isn't" | ✗ | ✓ | False | True |
| "I don't think so" | ✗ | ✓ | False | True |
| "maybe" | ✗ | ✗ | False | False |

**Esempi dettagliati**:
```python
# Attesa: True (domanda con risposta corretta "sì")
_analizza_yes_no("yes", True)           # True ✓
_analizza_yes_no("yeah", True)          # True ✓
_analizza_yes_no("absolutely", True)    # True ✓
_analizza_yes_no("it is", True)         # True ✓
_analizza_yes_no("no", True)            # False ✗
_analizza_yes_no("i don't think", True) # False ✗

# Attesa: False (domanda con risposta corretta "no")
_analizza_yes_no("no", False)           # True ✓
_analizza_yes_no("wrong", False)        # True ✓
_analizza_yes_no("yes", False)          # False ✗
```

---

### `_normalizza(testo)` (Private)

Applica normalizzazioni speech.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `testo` | `str` | Testo da normalizzare |

**Ritorna**: `str` - Testo normalizzato

**Esempio**:
```python
_normalizza("i used a speed boat")
# → "i used a speedboat"

_normalizza("my blood type is ab neg")
# → "my blood type is ab negative"
```

---

### `_analizza_fattuale(doc, testo, valore_atteso)` (Private)

Analizza risposte fattuali con multiple strategie.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `doc` | `spacy.Doc` | Documento SpaCy |
| `testo` | `str` | Testo originale |
| `valore_atteso` | `any` | Valore corretto |

**Ritorna**: `bool` - Se la risposta contiene il valore atteso

**Strategie di matching (in ordine)**:

#### 1. Match esatto
```python
if valore_str in testo_lower:
    return True
```
**Esempio**: `"1968" in "I was born in 1968"` → True

---

#### 2. Match parziale (parole composte)
```python
parti = valore_str.split()
if len(parti) > 1 and sum(1 for p in parti if p in testo_lower) >= len(parti) - 1:
    return True
```
**Esempio**: 
- Valore: `"Jacqueline Natla"`
- Risposta: `"Natla"` → Match parziale (1/2 parole, tolleranza 1) → True

---

#### 3. Match numerico
```python
if isinstance(valore_atteso, int) and str(valore_atteso) in re.findall(r'\d+', testo):
    return True
```
**Esempio**: 
- Valore: `1968`
- Risposta: `"nineteen sixty-eight (1968)"` → Estrae `1968` → True

---

#### 4. Match NER (Named Entities)
```python
if any(valore_str in ent.text.lower() for ent in doc.ents):
    return True
```
**Esempio**:
- Valore: `"Peru"`
- Risposta: `"The adventure started in Peru"`
- SpaCy riconosce "Peru" come GPE → True

---

#### 5. Match POS (PROPN/NOUN)
```python
if any(t.text.lower() in valore_str for t in doc if t.pos_ in ["PROPN", "NOUN"]):
    return True
```
**Esempio**:
- Valore: `"Winston"`
- Risposta: `"His name is Winston"`
- "Winston" è PROPN → True

---

**Pipeline completa**:

```
Risposta: "I think it was Winston"
Valore atteso: "Winston"

1. Match esatto: "winston" in "i think it was winston" → True ✓
   (Successo, ritorna True)

--- Se fosse fallito: ---

2. Match parziale: N/A (una sola parola)

3. Match numerico: N/A (non è un numero)

4. Match NER: SpaCy trova "Winston" come PERSON
   "winston" in "winston" → True ✓

5. Match POS: "Winston" è PROPN
   "winston" in "winston" → True ✓
```

---

### `analizza_risposta_multipla(testo, valori_attesi)`

Analizza risposte che devono contenere più elementi.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `testo` | `str` | Risposta dell'utente |
| `valori_attesi` | `list` | Lista di valori corretti |

**Ritorna**: `list` - Elementi trovati nella risposta

**Algoritmo per ogni valore in valori_attesi**:
```
1. Match esatto: valore in testo → aggiungi
2. Match parole significative: parti di valore (len>3) in testo → aggiungi
3. Match token SpaCy: token (len>3) in valore → aggiungi
```

**Esempio dettagliato**:
```python
valori_attesi = ["climbing", "shooting", "swimming", "archaeology", "martial arts"]
testo = "climbing, shooting and swimming"

# Processo:
# "climbing": "climbing" in testo → ✓ trovato
# "shooting": "shooting" in testo → ✓ trovato
# "swimming": "swimming" in testo → ✓ trovato
# "archaeology": "archaeology" in testo → ✗ non trovato
# "martial arts": "martial" o "arts" (len>3) in testo → ✗ non trovato

trovati = ["climbing", "shooting", "swimming"]
# 3 trovati su 5 possibili
```

**Esempio con match parziale**:
```python
valori_attesi = ["Heckler and Koch"]
testo = "I use Heckler Koch pistols"  # Manca "and"

# "heckler" (len=7 > 3) in testo → ✓
# trovato "Heckler and Koch" tramite match parziale
```

---

## 📊 Pipeline NLU Completa

```
┌─────────────────────────────────────────┐
│            INPUT: "yes it is"           │
└────────────────┬────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────┐
│          nlp(testo.lower())             │
│          SpaCy Processing               │
└────────────────┬────────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
        ▼                 ▼
┌───────────────┐ ┌───────────────────────┐
│   yes_no?     │ │      factual?         │
└───────┬───────┘ └───────────┬───────────┘
        │                     │
        ▼                     ▼
┌───────────────┐ ┌───────────────────────┐
│ Pattern Match │ │ 1. Match esatto       │
│ AFFIRM/NEGATE │ │ 2. Match parziale     │
└───────┬───────┘ │ 3. Match numerico     │
        │         │ 4. Match NER          │
        │         │ 5. Match POS          │
        │         └───────────┬───────────┘
        │                     │
        └──────────┬──────────┘
                   │
                   ▼
┌─────────────────────────────────────────┐
│           OUTPUT: True/False            │
└─────────────────────────────────────────┘
```

---

## 🔧 Troubleshooting

### Problema: "yes it is" non riconosciuto

**Causa**: Pattern non in AFFIRM  
**Soluzione**: Aggiunto "it is" e "it was" a AFFIRM

### Problema: "speed boat" non match "speedboat"

**Causa**: Speech recognition separa parole composte  
**Soluzione**: Dizionario NORM con normalizzazioni

### Problema: "Natla" non match "Jacqueline Natla"

**Causa**: Match esatto fallisce  
**Soluzione**: Match parziale con tolleranza parole

