# 📦 knowledge_base.py - Base di Conoscenza

La Knowledge Base contiene tutti i fatti su Lara Croft utilizzati dal sistema di dialogo.

---

## 📋 Struttura

### `LARA_FACTS`

Dizionario principale contenente tutti i fatti.

```python
LARA_FACTS = {
    "chiave_fatto": {
        "value": valore,              # Valore corretto
        "question_type": tipo,        # "factual" | "yes_no" | "multi_answer"
        "alternatives": [...],        # Alternative sbagliate
        "asked": False,               # Flag: già chiesto?
        "min_correct": N              # Solo per multi_answer
    },
    ...
}
```

---

### Campi di un Fatto

| Campo | Tipo | Obbligatorio | Descrizione |
|-------|------|--------------|-------------|
| `value` | `any` | ✓ | Valore corretto (int, str, bool, list) |
| `question_type` | `str` | ✓ | Tipo di domanda |
| `alternatives` | `list` | ✓ | Alternative sbagliate per liste/proposte |
| `asked` | `bool` | ✓ | Se il fatto è già stato chiesto |
| `min_correct` | `int` | Solo multi_answer | Minimo elementi richiesti |

---

### Tipi di Domanda

| Tipo | `value` type | Uso |
|------|--------------|-----|
| `"factual"` | `str`, `int` | Domande aperte WH |
| `"yes_no"` | `bool` | Domande sì/no |
| `"multi_answer"` | `list` | Domande con più risposte |

---

## 📊 Categorie di Fatti

### 👤 Biografia (6 fatti)

```python
"birth_year": {"value": 1968, "question_type": "factual", "alternatives": [1965, 1970, 1972]}
"birth_date": {"value": "February 14", ...}
"birth_place": {"value": "Wimbledon, London", ...}
"nationality": {"value": "British", ...}
"noble_title": {"value": "Countess of Abbingdon", ...}
"blood_type": {"value": "AB negative", ...}
```

---

### 👨‍👩‍👧 Famiglia (4 fatti)

```python
"father_name": {"value": "Lord Richard Croft", ...}
"mother_name": {"value": "Lady Amelia Croft", ...}
"butler_name": {"value": "Winston", ...}
"parents_fate": {"value": "plane crash", ...}
```

---

### 🎓 Educazione (3 fatti)

```python
"boarding_school": {"value": "Gordonstoun", ...}
"finishing_school": {"value": "Switzerland", ...}
"university_completed": {"value": False, "question_type": "yes_no", ...}
```

---

### 📏 Fisico (3 fatti)

```python
"height_cm": {"value": 175, ...}
"eye_color": {"value": "brown", ...}
"hair_color": {"value": "brown", ...}
```

---

### 🏰 Residenza (4 fatti)

```python
"mansion_location": {"value": "Surrey", ...}
"mansion_name": {"value": "Croft Manor", ...}
"mansion_has_pool": {"value": True, "question_type": "yes_no", ...}
"mansion_has_gym": {"value": True, "question_type": "yes_no", ...}
```

---

### 🎯 Abilità (4 fatti)

```python
"speaks_languages_count": {"value": 6, ...}
"martial_arts": {"value": True, "question_type": "yes_no", ...}
"weapon_preference": {"value": "dual pistols", ...}
"pistol_brand": {"value": "Heckler and Koch", ...}
```

---

### 📝 Multi-Answer (7 fatti)

```python
"lara_skills": {
    "value": ["climbing", "shooting", "swimming", "archaeology", "martial arts"],
    "question_type": "multi_answer",
    "min_correct": 3
}

"languages_spoken": {
    "value": ["English", "French", "German", "Spanish", "Japanese", "Italian"],
    "min_correct": 3
}

"tr1_locations": {
    "value": ["Peru", "Greece", "Egypt", "Atlantis"],
    "min_correct": 2
}

"tr2_locations": {
    "value": ["China", "Venice", "Tibet", "offshore rig"],
    "min_correct": 2
}

"tr3_locations": {
    "value": ["India", "Nevada", "London", "Antarctica"],
    "min_correct": 3
}

"lara_weapons": {
    "value": ["dual pistols", "shotgun", "uzis", "grenade launcher"],
    "min_correct": 2
}

"mansion_features": {
    "value": ["pool", "gym", "library", "treasure room"],
    "min_correct": 2
}
```

---

### 🎮 Tomb Raider I (5 fatti)

```python
"tr1_artifact": {"value": "Scion of Atlantis", ...}
"tr1_villain": {"value": "Jacqueline Natla", ...}
"tr1_first_location": {"value": "Peru", ...}
"tr1_has_egypt": {"value": True, "question_type": "yes_no", ...}
"tr1_has_greece": {"value": True, "question_type": "yes_no", ...}
```

---

### 🎮 Tomb Raider II (5 fatti)

```python
"tr2_artifact": {"value": "Dagger of Xian", ...}
"tr2_villain": {"value": "Marco Bartoli", ...}
"tr2_starts_in": {"value": "Great Wall of China", ...}
"tr2_has_venice": {"value": True, "question_type": "yes_no", ...}
"tr2_has_tibet": {"value": True, "question_type": "yes_no", ...}
```

---

### 🎮 Tomb Raider III (6 fatti)

```python
"tr3_artifact": {"value": "meteorite artifacts", ...}
"tr3_villain": {"value": "Dr. Willard", ...}
"tr3_first_location": {"value": "India", ...}
"tr3_has_london": {"value": True, "question_type": "yes_no", ...}
"tr3_final_location": {"value": "Antarctica", ...}
"tr3_area51": {"value": True, "question_type": "yes_no", ...}
```

---

### 🎮 Tomb Raider IV - The Last Revelation (6 fatti)

```python
"tr4_artifact": {"value": "Amulet of Horus", ...}
"tr4_villain": {"value": "Set", ...}
"tr4_location": {"value": "Egypt", ...}
"tr4_mentor": {"value": "Werner Von Croy", ...}
"tr4_young_lara_age": {"value": 16, ...}
"tr4_lara_presumed_dead": {"value": True, "question_type": "yes_no", ...}
```

---

### 🎮 Tomb Raider V - Chronicles (3 fatti)

```python
"tr5_rome_artifact": {"value": "Philosopher's Stone", ...}
"tr5_ireland_artifact": {"value": "Spear of Destiny", ...}
"tr5_has_submarine": {"value": True, "question_type": "yes_no", ...}
```

---

### 🎮 Tomb Raider VI - Angel of Darkness (5 fatti)

```python
"tr6_location_paris": {"value": True, "question_type": "yes_no", ...}
"tr6_location_prague": {"value": True, "question_type": "yes_no", ...}
"tr6_ally": {"value": "Kurtis Trent", ...}
"tr6_villain": {"value": "Eckhardt", ...}
"tr6_paintings_count": {"value": 5, ...}
```

---

### ✈️ Eventi (3 fatti)

```python
"plane_crash_year": {"value": 1984, ...}
"plane_crash_location": {"value": "Himalayas", ...}
"survival_weeks": {"value": 2, ...}
```

---

### 🎲 Hobby/Trivia (6 fatti)

```python
"hobby_motorbike": {"value": True, "question_type": "yes_no", ...}
"vehicle_in_tr2": {"value": "speedboat", ...}
"favorite_drink": {"value": "tea", ...}
"first_game_year": {"value": 1996, ...}
"original_developer": {"value": "Core Design", ...}
"lara_creator": {"value": "Toby Gard", ...}
```

---

## 📋 Costanti

### `PASS_THRESHOLD`

```python
PASS_THRESHOLD = 5
```
**Descrizione**: Numero minimo di risposte corrette per essere "assunti".

---

### `MAX_QUESTIONS`

```python
MAX_QUESTIONS = 8
```
**Descrizione**: Numero totale di domande per sessione.

---

## 📊 Statistiche

| Metrica | Valore |
|---------|--------|
| **Fatti totali** | 62 |
| **Fatti factual** | 41 |
| **Fatti yes_no** | 14 |
| **Fatti multi_answer** | 7 |
| **Categorie** | 14 |

---

## 🔧 Esempio Completo

```python
LARA_FACTS = {
    "birth_year": {
        "value": 1968,
        "question_type": "factual",
        "alternatives": [1965, 1970, 1972],
        "asked": False
    },
    "mansion_has_pool": {
        "value": True,
        "question_type": "yes_no",
        "alternatives": [],
        "asked": False
    },
    "lara_skills": {
        "value": ["climbing", "shooting", "swimming", "archaeology", "martial arts"],
        "question_type": "multi_answer",
        "min_correct": 3,
        "asked": False
    }
}
```

---

## 📝 Note per Estensione

Per aggiungere un nuovo fatto:

1. **Scegli una chiave** descrittiva in snake_case
2. **Determina il tipo**: factual, yes_no, o multi_answer
3. **Aggiungi alternative** plausibili ma sbagliate
4. **Per multi_answer**: imposta `min_correct`
5. **Aggiungi configurazione** in `nlg.py` → `FACT_CONFIG`

**Esempio**:
```python
# In knowledge_base.py
"new_fact": {
    "value": "correct_value",
    "question_type": "factual",
    "alternatives": ["wrong1", "wrong2"],
    "asked": False
}

# In nlg.py FACT_CONFIG
"new_fact": {"wh": "what", "verb": "be", "subject": "the new thing"}
```

