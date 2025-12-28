# 💬 nlg.py - Natural Language Generation

Il modulo NLG utilizza **SimpleNLG** per generare frasi grammaticalmente corrette in inglese.

---

## 📋 Inizializzazione SimpleNLG

```python
from simplenlg import NLGFactory, Realiser, Lexicon, Feature, Tense, InterrogativeType

lexicon = Lexicon.getDefaultLexicon()    # Lessico inglese
factory = NLGFactory(lexicon)             # Crea elementi grammaticali
realiser = Realiser(lexicon)              # Trasforma in testo
```

**Componenti**:
| Componente | Ruolo |
|------------|-------|
| `Lexicon` | Dizionario morfologico |
| `NLGFactory` | Crea frasi, clausole, sintagmi |
| `Realiser` | Realizza la struttura in testo |

---

## 📋 Configurazioni Domande

### `FACT_CONFIG`

Dizionario che configura la generazione dinamica delle domande.

**Struttura entry**:
```python
"chiave_fatto": {
    "wh": "what",           # Tipo WH question
    "verb": "be",           # Verbo principale
    "subject": "my name",   # Soggetto
    "object": "...",        # Oggetto (opzionale)
    "complement": "...",    # Complemento (opzionale)
    "tense": "past",        # Tempo verbale (opzionale)
    "context": "in TR1",    # Contesto da aggiungere (opzionale)
    "suffix": "in cm",      # Suffisso da aggiungere (opzionale)
    "yesno": True,          # Se è domanda yes/no (opzionale)
    "manual": "...",        # Template manuale (opzionale)
}
```

**Esempio configurazioni**:
```python
# WH question con tempo passato
"birth_year": {"wh": "when", "verb": "be", "subject": "I", "complement": "born", "tense": "past"}
# → "When was I born?"

# Yes/No question
"mansion_has_pool": {"yesno": True, "verb": "have", "subject": "my mansion", "object": "a swimming pool"}
# → "Does my mansion have a swimming pool?"

# Template manuale (casi complessi)
"lara_creator": {"manual": "Who created the character of Lara Croft?"}
```

---

### `WH_MAP`

Mappa tipi WH agli InterrogativeType di SimpleNLG.

```python
WH_MAP = {
    "what": InterrogativeType.WHAT_OBJECT,
    "which": InterrogativeType.WHAT_OBJECT,
    "where": InterrogativeType.WHERE,
    "who": InterrogativeType.WHO_OBJECT,
    "how": InterrogativeType.HOW,
    "how many": InterrogativeType.HOW_MANY,
}
```

**Nota**: `"when"` non è mappato perché SimpleNLG non ha `InterrogativeType.WHEN`, quindi viene gestito manualmente.

---

### `COMMENTI_OK` / `COMMENTI_NO`

Liste di commenti per feedback positivi/negativi.

```python
COMMENTI_OK = ["Impressive!", "Well done.", "You know your history.", "Excellent!"]
COMMENTI_NO = ["Disappointing.", "Amateur mistake.", "You need to study more."]
```

---

## 📖 Funzioni Helper (Private)

---

### `_crea_clause(config)`

Crea una clausola base da configurazione.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `config` | `dict` | Configurazione del fatto |

**Ritorna**: `SPhraseSpec` - Clausola SimpleNLG

**Comportamento**:
1. Crea clausola vuota
2. Imposta subject, verb
3. Imposta object se presente
4. Imposta complement se presente
5. Imposta tense=PAST se config["tense"]=="past"

**Esempio**:
```python
config = {"verb": "be", "subject": "I", "complement": "born", "tense": "past"}
clause = _crea_clause(config)
print(realiser.realiseSentence(clause))  # "I was born."
```

---

### `_aggiungi_contesto(frase, config)`

Aggiunge context/suffix alla frase.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `frase` | `str` | Frase generata |
| `config` | `dict` | Configurazione con context/suffix |

**Ritorna**: `str` - Frase con contesto aggiunto

**Esempio**:
```python
frase = "What did I recover?"
config = {"context": "in Tomb Raider I"}
result = _aggiungi_contesto(frase, config)
# → "What did I recover in Tomb Raider I?"
```

---

### `_genera_domanda_wh(config)`

Genera una domanda WH.

**Parametri**: `config` (dict)  
**Ritorna**: `str` - Domanda generata

**Algoritmo**:
```
1. Se "manual" in config → ritorna template manuale
2. Ottieni tipo WH (default: "what")
3. Se wh == "when":
   - Costruisci clausola yes/no
   - Prependi "When " manualmente
4. Altrimenti:
   - Imposta InterrogativeType da WH_MAP
   - Realizza frase
5. Aggiungi contesto se presente
```

**Esempio**:
```python
# WH "what"
config = {"wh": "what", "verb": "be", "subject": "my name"}
_genera_domanda_wh(config)  # "What is my name?"

# WH "when" (gestione speciale)
config = {"wh": "when", "verb": "be", "subject": "I", "complement": "born", "tense": "past"}
_genera_domanda_wh(config)  # "When was I born?"
```

---

### `_genera_domanda_yesno(config)`

Genera una domanda Yes/No.

**Parametri**: `config` (dict)  
**Ritorna**: `str` - Domanda generata

**Esempio**:
```python
config = {"verb": "have", "subject": "my mansion", "object": "a pool", "yesno": True}
_genera_domanda_yesno(config)  # "Does my mansion have a pool?"
```

---

## 📖 Funzioni Pubbliche

---

### `genera_saluto()`

Genera il saluto iniziale di Lara.

**Parametri**: Nessuno  
**Ritorna**: `str` - Saluto completo

**Struttura**:
```
"I am Lara Croft." + "I need a new assistant." + "I will test your knowledge." + "Let us begin."
```

**Implementazione**:
```python
c1 = factory.createClause()
c1.setSubject("I"); c1.setVerb("be"); c1.setComplement("Lara Croft")

c2 = factory.createClause()
c2.setSubject("I"); c2.setVerb("need"); c2.setObject("a new assistant")

c3 = factory.createClause()
c3.setSubject("I"); c3.setVerb("test"); c3.setObject("your knowledge")
c3.setFeature(Feature.TENSE, Tense.FUTURE)
```

**Output**:
```
"I am Lara Croft. I need a new assistant. I will test your knowledge. Let us begin."
```

---

### `genera_domanda(chiave)`

Genera una domanda per un fatto.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `chiave` | `str` | Chiave del fatto |

**Ritorna**: `str` - Domanda generata

**Comportamento**:
1. Se chiave non in FACT_CONFIG → fallback generico
2. Se config.yesno=True → `_genera_domanda_yesno()`
3. Altrimenti → `_genera_domanda_wh()`

**Esempi**:
```python
genera_domanda("birth_year")
# → "When was I born?"

genera_domanda("butler_name")
# → "What is my butler called?"

genera_domanda("mansion_has_pool")
# → "Does my mansion have a swimming pool?"

genera_domanda("fatto_sconosciuto")
# → "Tell me about fatto sconosciuto."
```

---

### `genera_domanda_proposta(chiave, valore)`

Genera una domanda proposal (sì/no con valore proposto).

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `chiave` | `str` | Chiave del fatto |
| `valore` | `any` | Valore da proporre |

**Ritorna**: `str` - Domanda proposal

**Algoritmo**:
1. Se chiave non configurata o manuale → usa template specifici
2. Costruisci clausola con valore proposto
3. Gestisci WH type per posizionare valore correttamente
4. Imposta InterrogativeType.YES_NO

**Esempi**:
```python
genera_domanda_proposta("birth_year", 1968)
# → "Was I born in 1968?"

genera_domanda_proposta("birth_year", 1970)
# → "Was I born in 1970?"

genera_domanda_proposta("butler_name", "Winston")
# → "Is my butler called Winston?"

genera_domanda_proposta("lara_creator", "Toby Gard")
# → "Was Toby Gard the creator of Lara Croft?"
```

---

### `genera_domanda_lista(chiave, valore, alternative)`

Genera una domanda a scelta multipla.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `chiave` | `str` | Chiave del fatto |
| `valore` | `any` | Valore corretto |
| `alternative` | `list` | Alternative sbagliate |

**Ritorna**: `tuple[str, list, int]` - (domanda, opzioni, indice_corretto)

**Algoritmo**:
1. Prendi max 2 alternative random
2. Crea lista [valore] + alternative
3. Mescola (shuffle)
4. Trova indice risposta corretta
5. Genera intro con `genera_domanda()`
6. Formatta opzioni come "A) ..., B) ..., or C) ..."

**Esempio**:
```python
domanda, opzioni, idx = genera_domanda_lista("birth_year", 1968, [1965, 1970, 1972])

print(domanda)
# "When was I born? A) 1970, B) 1968, or C) 1965"

print(opzioni)
# [1970, 1968, 1965]

print(idx)
# 1 (posizione di 1968)
```

---

### `genera_domanda_multi(chiave, min_richiesti)`

Genera una domanda multi_answer.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `chiave` | `str` | Chiave del fatto |
| `min_richiesti` | `int` | Minimo elementi richiesti |

**Ritorna**: `str` - Domanda con indicazione minimo

**Esempio**:
```python
genera_domanda_multi("lara_skills", 3)
# → "What are my main skills and abilities? (Name at least 3)"
```

---

### `genera_feedback_ok()`

Genera feedback per risposta corretta.

**Parametri**: Nessuno  
**Ritorna**: `str` - Feedback positivo

**Struttura**:
```
"That is correct." + random(COMMENTI_OK)
```

**Esempi**:
```
"That is correct. Impressive!"
"That is correct. Well done."
"That is correct. Excellent!"
```

---

### `genera_feedback_no(valore)`

Genera feedback per risposta sbagliata.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `valore` | `any` | Valore corretto |

**Ritorna**: `str` - Feedback negativo con risposta corretta

**Comportamento speciale**:
| Tipo `valore` | Visualizzato come |
|---------------|-------------------|
| `True` | "Yes" |
| `False` | "No" |
| altro | `str(valore)` |

**Esempi**:
```python
genera_feedback_no(1968)
# → "Wrong. The correct answer is 1968. Disappointing."

genera_feedback_no(True)
# → "Wrong. The correct answer is Yes. Amateur mistake."

genera_feedback_no(False)
# → "Wrong. The correct answer is No. You need to study more."
```

---

### `genera_feedback_multi(corretta, trovati, valori_attesi, min_richiesti)`

Genera feedback per risposta multi_answer.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `corretta` | `bool` | Se la risposta è sufficiente |
| `trovati` | `list` | Elementi trovati |
| `valori_attesi` | `list` | Tutti i valori corretti |
| `min_richiesti` | `int` | Minimo richiesto |

**Ritorna**: `str` - Feedback multi_answer

**Esempi**:
```python
# Risposta corretta
genera_feedback_multi(True, ["climbing", "shooting", "swimming"], [...], 3)
# → "You named 3 correctly. Impressive!"

# Risposta insufficiente
genera_feedback_multi(False, ["climbing"], ["climbing", "shooting", "swimming", ...], 3)
# → "Insufficient. You got 1/3. Missing: shooting, swimming, archaeology."
```

---

### `genera_conclusione(assunto, punteggio, perc)`

Genera la conclusione finale.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `assunto` | `bool` | Se l'utente è assunto |
| `punteggio` | `str` | Stringa "X/Y" |
| `perc` | `float` | Percentuale corrette |

**Ritorna**: `str` - Conclusione completa

**Logica**:
| Condizione | Messaggio |
|------------|-----------|
| `assunto=True, perc>=70` | "You are hired. Welcome to the team!" |
| `assunto=True, perc<70` | "You are hired. You barely made it." |
| `assunto=False, perc<30` | "You failed the interview. Pathetic." |
| `assunto=False, perc>=30` | "You failed the interview. Come back when you have studied more." |

**Esempi**:
```python
genera_conclusione(True, "6/8", 75.0)
# → "Score: 6/8 (75%). You are hired. Welcome to the team!"

genera_conclusione(True, "5/8", 62.5)
# → "Score: 5/8 (62%). You are hired. You barely made it."

genera_conclusione(False, "2/8", 25.0)
# → "Score: 2/8 (25%). You failed the interview. Pathetic."

genera_conclusione(False, "4/8", 50.0)
# → "Score: 4/8 (50%). You failed the interview. Come back when you have studied more."
```

---

## 📊 Pipeline NLG

```
┌─────────────────┐
│  FACT_CONFIG    │ ← Configurazione dichiarativa
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ _crea_clause()  │ ← Crea struttura grammaticale
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ InterrogativeType│ ← Imposta tipo domanda
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│    Realiser     │ ← Genera testo finale
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ _aggiungi_contesto() │ ← Aggiunge suffissi
└─────────────────┘
```

