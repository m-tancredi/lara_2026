# 📖 cfg_parser.py - Parser CFG con NLTK

Modulo bonus che implementa un approccio alternativo all'NLU usando Context-Free Grammar.

---

## 📋 Dipendenze

```bash
pip install nltk
```

---

## 📋 Grammatica CFG

```python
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
```

**Simboli**:
| Simbolo | Descrizione | Esempi |
|---------|-------------|--------|
| S | Start symbol | - |
| AFFIRMATIVE | Risposte positive | yes, yeah, correct |
| NEGATIVE | Risposte negative | no, nope, wrong |
| FACTUAL | Fatti generici | the scion, dual pistols |
| YEAR | Anni | 1968, 1996 |
| NAME | Nomi propri | Winston, Lord Croft |

---

## 📖 Funzioni

### `analizza_con_cfg(testo, valore_atteso)`

Analizza una risposta usando il parser CFG.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `testo` | `str` | Risposta utente |
| `valore_atteso` | `any` | Valore corretto |

**Ritorna**: `bool` - Se la risposta è corretta

**Algoritmo**:
```
1. Tokenizza testo (split su spazi)
2. Prova a parsare con CFG
3. Se parse OK:
   - AFFIRMATIVE → valore_atteso is True
   - NEGATIVE → valore_atteso is False
   - YEAR → confronta numero
   - NAME/FACTUAL → cerca valore_atteso nelle foglie
4. Se parse fallisce:
   - Fallback: substring match
```

**Esempi**:
```python
analizza_con_cfg("yes", True)      # True (AFFIRMATIVE)
analizza_con_cfg("no", False)      # True (NEGATIVE)
analizza_con_cfg("1968", 1968)     # True (YEAR match)
analizza_con_cfg("Winston", "Winston")  # True (NAME match)
analizza_con_cfg("maybe", True)    # False (parse fallito, "true" not in "maybe")
```

---

## 📊 Albero di Parse

**Input**: `"yes"`
```
      S
      |
 AFFIRMATIVE
      |
    'yes'
```

**Input**: `"1968"`
```
      S
      |
    YEAR
      |
    NUM
      |
   '1968'
```

**Input**: `"lord croft"`
```
       S
       |
     NAME
    /    \
 TITLE  PROPN
   |      |
 'lord' 'croft'
```

---

## 🔄 CFG vs SpaCy

| Aspetto | CFG (NLTK) | SpaCy |
|---------|------------|-------|
| **Approccio** | Rule-based | Statistical |
| **Copertura** | Solo termini in grammatica | Qualsiasi testo |
| **Precisione** | Alta per termini noti | Media-alta |
| **Flessibilità** | Bassa | Alta |
| **Velocità** | Veloce | Veloce |
| **Offline** | ✓ | ✓ |

**Quando usare CFG**: Input prevedibili, domini chiusi  
**Quando usare SpaCy**: Input libero, domini aperti

---

## 📝 Integrazione

```python
# main.py
USE_CFG = "--cfg" in sys.argv

if USE_CFG:
    from cfg_parser import analizza_con_cfg

# Nel loop domande
if USE_CFG:
    corretta = analizza_con_cfg(risposta, valore)
else:
    corretta = valuta_fattuale(chiave, risposta)
```

**Attivazione**: `python main.py --cfg`

