"""NLG: generazione domande con SimpleNLG."""

import random
from simplenlg import NLGFactory, Realiser, Lexicon, Feature, Tense, InterrogativeType

lexicon = Lexicon.getDefaultLexicon()
factory = NLGFactory(lexicon)
realiser = Realiser(lexicon)

# Configurazione domande (wh/verb/subject/tense/context/manual)
FACT_CONFIG = {
    # Biografia
    "birth_year": {"wh": "when", "verb": "be", "subject": "I", "complement": "born", "tense": "past"},
    "birth_date": {"wh": "when", "verb": "be", "subject": "my birthday"},
    "birth_place": {"wh": "where", "verb": "be", "subject": "I", "complement": "born", "tense": "past"},
    "nationality": {"wh": "what", "verb": "be", "subject": "my nationality"},
    "noble_title": {"wh": "what", "verb": "be", "subject": "my noble title"},
    "blood_type": {"wh": "what", "verb": "be", "subject": "my blood type"},
    # Famiglia
    "father_name": {"wh": "what", "verb": "be", "subject": "my father's name", "tense": "past"},
    "mother_name": {"wh": "what", "verb": "be", "subject": "my mother's name", "tense": "past"},
    "butler_name": {"wh": "what", "verb": "be", "subject": "my butler", "complement": "called"},
    "parents_fate": {"wh": "how", "verb": "die", "subject": "my parents", "tense": "past"},
    # Educazione
    "boarding_school": {"wh": "which", "verb": "attend", "subject": "I", "object": "boarding school", "tense": "past"},
    "finishing_school": {"wh": "where", "verb": "attend", "subject": "I", "object": "finishing school", "tense": "past"},
    "university_completed": {"yesno": True, "verb": "complete", "subject": "I", "object": "my university education", "tense": "past"},
    # Fisico
    "height_cm": {"wh": "what", "verb": "be", "subject": "my height", "suffix": "in centimeters"},
    "eye_color": {"wh": "what", "verb": "be", "subject": "my eye color"},
    "hair_color": {"wh": "what", "verb": "be", "subject": "my hair color"},
    # Residenza
    "mansion_location": {"wh": "where", "verb": "be", "subject": "my mansion", "complement": "located"},
    "mansion_name": {"wh": "what", "verb": "be", "subject": "my family estate", "complement": "called"},
    "mansion_has_pool": {"yesno": True, "verb": "have", "subject": "my mansion", "object": "a swimming pool"},
    "mansion_has_gym": {"yesno": True, "verb": "be", "subject": "there", "complement": "a gym in my manor"},
    # Abilità
    "speaks_languages_count": {"manual": "How many languages do I speak?"},
    "martial_arts": {"yesno": True, "verb": "be", "subject": "I", "complement": "trained in martial arts"},
    "weapon_preference": {"wh": "what", "verb": "be", "subject": "my signature weapon"},
    "pistol_brand": {"wh": "what", "verb": "be", "subject": "the brand", "complement": "of my pistols"},
    # Multi-answer
    "lara_skills": {"manual": "What are my main skills and abilities?"},
    "languages_spoken": {"manual": "What languages do I speak?"},
    "tr1_locations": {"manual": "Which locations did I visit in Tomb Raider I?"},
    "tr2_locations": {"manual": "Which locations did I visit in Tomb Raider II?"},
    "tr3_locations": {"manual": "Which locations did I visit in Tomb Raider III?"},
    "lara_weapons": {"manual": "What weapons have I used in my adventures?"},
    "mansion_features": {"manual": "What features does my mansion have?"},
    # TR1-6
    "tr1_artifact": {"wh": "what", "verb": "recover", "subject": "I", "context": "in Tomb Raider I", "tense": "past"},
    "tr1_villain": {"wh": "who", "verb": "be", "subject": "the villain", "context": "in Tomb Raider I", "tense": "past"},
    "tr1_first_location": {"wh": "where", "verb": "begin", "subject": "my first adventure", "tense": "past"},
    "tr1_has_egypt": {"yesno": True, "verb": "travel", "subject": "I", "complement": "to Egypt in Tomb Raider I", "tense": "past"},
    "tr1_has_greece": {"yesno": True, "verb": "visit", "subject": "I", "object": "Greece", "context": "in Tomb Raider I", "tense": "past"},
    "tr2_artifact": {"wh": "what", "verb": "seek", "subject": "I", "context": "in Tomb Raider II", "tense": "past"},
    "tr2_villain": {"wh": "who", "verb": "be", "subject": "the antagonist", "context": "in Tomb Raider II", "tense": "past"},
    "tr2_starts_in": {"wh": "where", "verb": "begin", "subject": "Tomb Raider II", "tense": "past"},
    "tr2_has_venice": {"yesno": True, "verb": "explore", "subject": "I", "object": "Venice", "context": "in Tomb Raider II", "tense": "past"},
    "tr2_has_tibet": {"yesno": True, "verb": "travel", "subject": "I", "complement": "to Tibet in Tomb Raider II", "tense": "past"},
    "tr3_artifact": {"wh": "what", "verb": "search for", "subject": "I", "context": "in Tomb Raider III", "tense": "past"},
    "tr3_villain": {"wh": "who", "verb": "be", "subject": "the villain", "context": "in Tomb Raider III", "tense": "past"},
    "tr3_first_location": {"wh": "where", "verb": "begin", "subject": "Tomb Raider III", "tense": "past"},
    "tr3_has_london": {"yesno": True, "verb": "explore", "subject": "I", "object": "London", "context": "in Tomb Raider III", "tense": "past"},
    "tr3_final_location": {"wh": "where", "verb": "end", "subject": "Tomb Raider III", "tense": "past"},
    "tr3_area51": {"yesno": True, "verb": "infiltrate", "subject": "I", "object": "Area 51", "context": "in Tomb Raider III", "tense": "past"},
    "tr4_artifact": {"wh": "what", "verb": "be", "subject": "the central artifact", "context": "in The Last Revelation"},
    "tr4_villain": {"wh": "which", "verb": "face", "subject": "I", "object": "god", "context": "in The Last Revelation", "tense": "past"},
    "tr4_location": {"wh": "where", "verb": "be", "subject": "The Last Revelation", "complement": "set"},
    "tr4_mentor": {"wh": "who", "verb": "be", "subject": "my mentor", "context": "in The Last Revelation", "tense": "past"},
    "tr4_young_lara_age": {"manual": "How old was I in the flashback sequences?"},
    "tr4_lara_presumed_dead": {"yesno": True, "verb": "presume", "subject": "I", "complement": "dead at the end of The Last Revelation", "tense": "past"},
    "tr5_rome_artifact": {"wh": "what", "verb": "seek", "subject": "I", "context": "in Rome in Chronicles", "tense": "past"},
    "tr5_ireland_artifact": {"wh": "what", "verb": "search for", "subject": "I", "context": "in Ireland in Chronicles", "tense": "past"},
    "tr5_has_submarine": {"yesno": True, "verb": "explore", "subject": "I", "object": "a submarine", "context": "in Chronicles", "tense": "past"},
    "tr6_location_paris": {"yesno": True, "verb": "travel", "subject": "I", "complement": "to Paris in Angel of Darkness", "tense": "past"},
    "tr6_location_prague": {"yesno": True, "verb": "visit", "subject": "I", "object": "Prague", "context": "in Angel of Darkness", "tense": "past"},
    "tr6_ally": {"wh": "who", "verb": "be", "subject": "my ally", "context": "in Angel of Darkness", "tense": "past"},
    "tr6_villain": {"wh": "who", "verb": "be", "subject": "the villain", "context": "in Angel of Darkness", "tense": "past"},
    "tr6_paintings_count": {"manual": "How many Obscura paintings are there?"},
    # Eventi
    "plane_crash_year": {"wh": "when", "verb": "survive", "subject": "I", "object": "a plane crash", "tense": "past"},
    "plane_crash_location": {"wh": "where", "verb": "occur", "subject": "the plane crash", "tense": "past"},
    "survival_weeks": {"manual": "How many weeks did I survive alone after the crash?"},
    # Hobby/Trivia
    "hobby_motorbike": {"yesno": True, "verb": "ride", "subject": "I", "object": "motorcycles"},
    "vehicle_in_tr2": {"wh": "what", "verb": "use", "subject": "I", "object": "vehicle", "context": "in Venice in Tomb Raider II", "tense": "past"},
    "favorite_drink": {"wh": "what", "verb": "be", "subject": "my favorite drink"},
    "first_game_year": {"wh": "when", "verb": "release", "subject": "the first Tomb Raider game", "tense": "past"},
    "original_developer": {"wh": "who", "verb": "develop", "subject": "Tomb Raider", "complement": "originally", "tense": "past"},
    "lara_creator": {"manual": "Who created the character of Lara Croft?"},
}

COMMENTI_OK = ["Impressive!", "Well done.", "You know your history.", "Excellent!"]
COMMENTI_NO = ["Disappointing.", "Amateur mistake.", "You need to study more."]

WH_MAP = {
    "what": InterrogativeType.WHAT_OBJECT, "which": InterrogativeType.WHAT_OBJECT,
    "where": InterrogativeType.WHERE, "who": InterrogativeType.WHO_OBJECT,
    "how": InterrogativeType.HOW, "how many": InterrogativeType.HOW_MANY,
}


def _crea_clause(config):
    """Crea clause base da config."""
    clause = factory.createClause()
    clause.setSubject(config["subject"])
    clause.setVerb(config["verb"])
    if "object" in config:
        clause.setObject(config["object"])
    if "complement" in config:
        clause.setComplement(config["complement"])
    if config.get("tense") == "past":
        clause.setFeature(Feature.TENSE, Tense.PAST)
    return clause


def _aggiungi_contesto(frase, config):
    """Aggiunge context/suffix alla frase."""
    for key in ["context", "suffix"]:
        if key in config:
            frase = frase.rstrip("?") + " " + config[key] + "?"
    return frase


def _genera_domanda_wh(config):
    if "manual" in config:
        return config["manual"]
    wh = config.get("wh", "what")
    if wh == "when":
        clause = _crea_clause(config)
        clause.setFeature(Feature.INTERROGATIVE_TYPE, InterrogativeType.YES_NO)
        frase = "When " + realiser.realiseSentence(clause)[0].lower() + realiser.realiseSentence(clause)[1:]
        return _aggiungi_contesto(frase, config)
    clause = _crea_clause(config)
    if wh in WH_MAP:
        clause.setFeature(Feature.INTERROGATIVE_TYPE, WH_MAP[wh])
    return _aggiungi_contesto(realiser.realiseSentence(clause), config)


def _genera_domanda_yesno(config):
    if "manual" in config:
        return config["manual"]
    clause = _crea_clause(config)
    clause.setFeature(Feature.INTERROGATIVE_TYPE, InterrogativeType.YES_NO)
    return _aggiungi_contesto(realiser.realiseSentence(clause), config)


def genera_saluto():
    c1, c2, c3 = factory.createClause(), factory.createClause(), factory.createClause()
    c1.setSubject("I"); c1.setVerb("be"); c1.setComplement("Lara Croft")
    c2.setSubject("I"); c2.setVerb("need"); c2.setObject("a new assistant")
    c3.setSubject("I"); c3.setVerb("test"); c3.setObject("your knowledge"); c3.setFeature(Feature.TENSE, Tense.FUTURE)
    return f"{realiser.realiseSentence(c1)} {realiser.realiseSentence(c2)} {realiser.realiseSentence(c3)} Let us begin."


def genera_domanda(chiave):
    if chiave not in FACT_CONFIG:
        return f"Tell me about {chiave.replace('_', ' ')}."
    config = FACT_CONFIG[chiave]
    return _genera_domanda_yesno(config) if config.get("yesno") else _genera_domanda_wh(config)


def genera_domanda_proposta(chiave, valore):
    if chiave not in FACT_CONFIG:
        return f"Is the answer {valore}?"
    config = FACT_CONFIG[chiave]
    
    # Casi manuali
    if "manual" in config or "subject" not in config:
        if "creator" in chiave: return f"Was {valore} the creator of Lara Croft?"
        if "paintings" in chiave: return f"Are there {valore} Obscura paintings?"
        if "age" in chiave: return f"Was I {valore} years old in the flashback?"
        if "weeks" in chiave: return f"Did I survive {valore} weeks alone?"
        return f"Is the answer {valore}?"
    
    clause = factory.createClause()
    clause.setSubject(config["subject"])
    clause.setVerb(config["verb"])
    
    wh = config.get("wh", "")
    if wh in ["when", "where"]:
        clause.setComplement(f"{config.get('complement', '')} in {valore}".strip())
    elif wh == "who" or wh in ["how many", "how old"]:
        clause.setComplement(str(valore))
    elif "object" in config and config["object"] in ["artifact", "weapon", "vehicle"]:
        clause.setObject(f"the {valore}")
    elif "object" in config:
        clause.setObject(str(valore))
    else:
        clause.setComplement(str(valore))
    
    if config.get("tense") == "past":
        clause.setFeature(Feature.TENSE, Tense.PAST)
    clause.setFeature(Feature.INTERROGATIVE_TYPE, InterrogativeType.YES_NO)
    return _aggiungi_contesto(realiser.realiseSentence(clause), config)


def genera_domanda_lista(chiave, valore, alternative):
    alt = random.sample(alternative, min(2, len(alternative)))
    opzioni = [valore] + alt
    random.shuffle(opzioni)
    idx = opzioni.index(valore)
    intro = genera_domanda(chiave).rstrip("?")
    opts = [f"{chr(65+i)}) {o}" for i, o in enumerate(opzioni)]
    return f"{intro}? {', '.join(opts[:-1])}, or {opts[-1]}", opzioni, idx


def genera_feedback_ok():
    c = factory.createClause()
    c.setSubject("that"); c.setVerb("be"); c.setComplement("correct")
    return f"{realiser.realiseSentence(c)} {random.choice(COMMENTI_OK)}"


def genera_feedback_no(valore):
    valore_str = "Yes" if valore is True else "No" if valore is False else str(valore)
    c = factory.createClause()
    c.setSubject("the correct answer"); c.setVerb("be"); c.setComplement(valore_str)
    return f"Wrong. {realiser.realiseSentence(c)} {random.choice(COMMENTI_NO)}"


def genera_domanda_multi(chiave, min_richiesti):
    return f"{genera_domanda(chiave).rstrip('?')}? (Name at least {min_richiesti})"


def genera_feedback_multi(corretta, trovati, valori_attesi, min_richiesti):
    if corretta:
        c = factory.createClause()
        c.setSubject("you"); c.setVerb("name"); c.setObject(f"{len(trovati)} correctly")
        c.setFeature(Feature.TENSE, Tense.PAST)
        return f"{realiser.realiseSentence(c)} {random.choice(COMMENTI_OK)}"
    mancanti = [v for v in valori_attesi if v not in trovati][:3]
    return f"Insufficient. You got {len(trovati)}/{min_richiesti}. Missing: {', '.join(mancanti)}."


def genera_conclusione(assunto, punteggio, perc):
    c = factory.createClause()
    c.setSubject("you")
    if assunto:
        c.setVerb("be"); c.setComplement("hired")
        msg = "Welcome to the team!" if perc >= 70 else "You barely made it."
    else:
        c.setVerb("fail"); c.setObject("the interview"); c.setFeature(Feature.TENSE, Tense.PAST)
        msg = "Pathetic." if perc < 30 else "Come back when you have studied more."
    return f"Score: {punteggio} ({perc:.0f}%). {realiser.realiseSentence(c)} {msg}"
