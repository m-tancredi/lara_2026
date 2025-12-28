"""Knowledge Base: fatti su Lara Croft."""

LARA_FACTS = {
    # Biografia
    "birth_year": {"value": 1968, "question_type": "factual", "alternatives": [1965, 1970, 1972], "asked": False},
    "birth_date": {"value": "February 14", "question_type": "factual", "alternatives": ["March 21", "July 4"], "asked": False},
    "birth_place": {"value": "Wimbledon, London", "question_type": "factual", "alternatives": ["Manchester", "Oxford"], "asked": False},
    "nationality": {"value": "British", "question_type": "factual", "alternatives": ["American", "French"], "asked": False},
    "noble_title": {"value": "Countess of Abbingdon", "question_type": "factual", "alternatives": ["Duchess of York"], "asked": False},
    "blood_type": {"value": "AB negative", "question_type": "factual", "alternatives": ["O positive", "A negative"], "asked": False},
    # Famiglia
    "father_name": {"value": "Lord Richard Croft", "question_type": "factual", "alternatives": ["Lord Edward Croft"], "asked": False},
    "mother_name": {"value": "Lady Amelia Croft", "question_type": "factual", "alternatives": ["Lady Victoria Croft"], "asked": False},
    "butler_name": {"value": "Winston", "question_type": "factual", "alternatives": ["Alfred", "James"], "asked": False},
    "parents_fate": {"value": "plane crash", "question_type": "factual", "alternatives": ["car accident"], "asked": False},
    # Educazione
    "boarding_school": {"value": "Gordonstoun", "question_type": "factual", "alternatives": ["Eton", "Harrow"], "asked": False},
    "finishing_school": {"value": "Switzerland", "question_type": "factual", "alternatives": ["France", "Austria"], "asked": False},
    "university_completed": {"value": False, "question_type": "yes_no", "alternatives": [], "asked": False},
    # Fisico
    "height_cm": {"value": 175, "question_type": "factual", "alternatives": [165, 170, 180], "asked": False},
    "eye_color": {"value": "brown", "question_type": "factual", "alternatives": ["blue", "green"], "asked": False},
    "hair_color": {"value": "brown", "question_type": "factual", "alternatives": ["black", "blonde"], "asked": False},
    # Residenza
    "mansion_location": {"value": "Surrey", "question_type": "factual", "alternatives": ["Kent", "Essex"], "asked": False},
    "mansion_name": {"value": "Croft Manor", "question_type": "factual", "alternatives": ["Croft Castle"], "asked": False},
    "mansion_has_pool": {"value": True, "question_type": "yes_no", "alternatives": [], "asked": False},
    "mansion_has_gym": {"value": True, "question_type": "yes_no", "alternatives": [], "asked": False},
    # Abilità
    "speaks_languages_count": {"value": 6, "question_type": "factual", "alternatives": [3, 4, 8], "asked": False},
    "martial_arts": {"value": True, "question_type": "yes_no", "alternatives": [], "asked": False},
    "weapon_preference": {"value": "dual pistols", "question_type": "factual", "alternatives": ["shotgun"], "asked": False},
    "pistol_brand": {"value": "Heckler and Koch", "question_type": "factual", "alternatives": ["Beretta", "Glock"], "asked": False},
    # Multi-answer
    "lara_skills": {"value": ["climbing", "shooting", "swimming", "archaeology", "martial arts"], "question_type": "multi_answer", "min_correct": 3, "asked": False},
    "languages_spoken": {"value": ["English", "French", "German", "Spanish", "Japanese", "Italian"], "question_type": "multi_answer", "min_correct": 3, "asked": False},
    "tr1_locations": {"value": ["Peru", "Greece", "Egypt", "Atlantis"], "question_type": "multi_answer", "min_correct": 2, "asked": False},
    "tr2_locations": {"value": ["China", "Venice", "Tibet", "offshore rig"], "question_type": "multi_answer", "min_correct": 2, "asked": False},
    "tr3_locations": {"value": ["India", "Nevada", "London", "Antarctica"], "question_type": "multi_answer", "min_correct": 3, "asked": False},
    "lara_weapons": {"value": ["dual pistols", "shotgun", "uzis", "grenade launcher"], "question_type": "multi_answer", "min_correct": 2, "asked": False},
    "mansion_features": {"value": ["pool", "gym", "library", "treasure room"], "question_type": "multi_answer", "min_correct": 2, "asked": False},
    # TR1
    "tr1_artifact": {"value": "Scion of Atlantis", "question_type": "factual", "alternatives": ["Holy Grail"], "asked": False},
    "tr1_villain": {"value": "Jacqueline Natla", "question_type": "factual", "alternatives": ["Marco Bartoli"], "asked": False},
    "tr1_first_location": {"value": "Peru", "question_type": "factual", "alternatives": ["Egypt", "Greece"], "asked": False},
    "tr1_has_egypt": {"value": True, "question_type": "yes_no", "alternatives": [], "asked": False},
    "tr1_has_greece": {"value": True, "question_type": "yes_no", "alternatives": [], "asked": False},
    # TR2
    "tr2_artifact": {"value": "Dagger of Xian", "question_type": "factual", "alternatives": ["Scion of Atlantis"], "asked": False},
    "tr2_villain": {"value": "Marco Bartoli", "question_type": "factual", "alternatives": ["Jacqueline Natla"], "asked": False},
    "tr2_starts_in": {"value": "Great Wall of China", "question_type": "factual", "alternatives": ["Venice"], "asked": False},
    "tr2_has_venice": {"value": True, "question_type": "yes_no", "alternatives": [], "asked": False},
    "tr2_has_tibet": {"value": True, "question_type": "yes_no", "alternatives": [], "asked": False},
    # TR3
    "tr3_artifact": {"value": "meteorite artifacts", "question_type": "factual", "alternatives": ["Dagger of Xian"], "asked": False},
    "tr3_villain": {"value": "Dr. Willard", "question_type": "factual", "alternatives": ["Marco Bartoli"], "asked": False},
    "tr3_first_location": {"value": "India", "question_type": "factual", "alternatives": ["London", "Nevada"], "asked": False},
    "tr3_has_london": {"value": True, "question_type": "yes_no", "alternatives": [], "asked": False},
    "tr3_final_location": {"value": "Antarctica", "question_type": "factual", "alternatives": ["London"], "asked": False},
    "tr3_area51": {"value": True, "question_type": "yes_no", "alternatives": [], "asked": False},
    # TR4
    "tr4_artifact": {"value": "Amulet of Horus", "question_type": "factual", "alternatives": ["Dagger of Xian"], "asked": False},
    "tr4_villain": {"value": "Set", "question_type": "factual", "alternatives": ["Anubis", "Ra"], "asked": False},
    "tr4_location": {"value": "Egypt", "question_type": "factual", "alternatives": ["Greece", "Peru"], "asked": False},
    "tr4_mentor": {"value": "Werner Von Croy", "question_type": "factual", "alternatives": ["Jean-Yves"], "asked": False},
    "tr4_young_lara_age": {"value": 16, "question_type": "factual", "alternatives": [14, 18], "asked": False},
    "tr4_lara_presumed_dead": {"value": True, "question_type": "yes_no", "alternatives": [], "asked": False},
    # TR5
    "tr5_rome_artifact": {"value": "Philosopher's Stone", "question_type": "factual", "alternatives": ["Spear of Destiny"], "asked": False},
    "tr5_ireland_artifact": {"value": "Spear of Destiny", "question_type": "factual", "alternatives": ["Philosopher's Stone"], "asked": False},
    "tr5_has_submarine": {"value": True, "question_type": "yes_no", "alternatives": [], "asked": False},
    # TR6
    "tr6_location_paris": {"value": True, "question_type": "yes_no", "alternatives": [], "asked": False},
    "tr6_location_prague": {"value": True, "question_type": "yes_no", "alternatives": [], "asked": False},
    "tr6_ally": {"value": "Kurtis Trent", "question_type": "factual", "alternatives": ["Zip", "Alister"], "asked": False},
    "tr6_villain": {"value": "Eckhardt", "question_type": "factual", "alternatives": ["Karel"], "asked": False},
    "tr6_paintings_count": {"value": 5, "question_type": "factual", "alternatives": [3, 4, 7], "asked": False},
    # Eventi
    "plane_crash_year": {"value": 1984, "question_type": "factual", "alternatives": [1980, 1986], "asked": False},
    "plane_crash_location": {"value": "Himalayas", "question_type": "factual", "alternatives": ["Alps", "Andes"], "asked": False},
    "survival_weeks": {"value": 2, "question_type": "factual", "alternatives": [1, 3, 4], "asked": False},
    # Hobby/Trivia
    "hobby_motorbike": {"value": True, "question_type": "yes_no", "alternatives": [], "asked": False},
    "vehicle_in_tr2": {"value": "speedboat", "question_type": "factual", "alternatives": ["gondola"], "asked": False},
    "favorite_drink": {"value": "tea", "question_type": "factual", "alternatives": ["coffee", "whisky"], "asked": False},
    "first_game_year": {"value": 1996, "question_type": "factual", "alternatives": [1994, 1997], "asked": False},
    "original_developer": {"value": "Core Design", "question_type": "factual", "alternatives": ["Crystal Dynamics"], "asked": False},
    "lara_creator": {"value": "Toby Gard", "question_type": "factual", "alternatives": ["Hideo Kojima"], "asked": False},
}

PASS_THRESHOLD = 5
MAX_QUESTIONS = 8
