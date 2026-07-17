from expert_system.rules import ProfilEleve, evaluer_regles, backward_chaining, evaluer_potentiel

def analyser_profil(profil: dict):
    """Analyse le profil de l'élève (Forward Chaining)"""
    eleve = ProfilEleve(
        serie=profil.get('serie', ''),
        moyenne_maths=profil.get('moyenne_maths', 0),
        moyenne_physique=profil.get('moyenne_physique', 0),
        moyenne_svt=profil.get('moyenne_svt', 0),
        moyenne_francais=profil.get('moyenne_francais', 0),
        interet=profil.get('interet', ''),
        moyenne_annuelle_maths=profil.get('moyenne_annuelle_maths', 0),
        progression=profil.get('progression', 'stable'),
        nombre_annees_bon_niveau=profil.get('nombre_annees_bon_niveau', 0)
    )
    resultats = evaluer_regles(eleve)
    return resultats


def expliquer_filiere(filiere: str, profil: dict):
    """Explique pourquoi une filière est recommandée (Backward Chaining)"""
    eleve = ProfilEleve(
        serie=profil.get('serie', ''),
        moyenne_maths=profil.get('moyenne_maths', 0),
        moyenne_physique=profil.get('moyenne_physique', 0),
        moyenne_svt=profil.get('moyenne_svt', 0),
        moyenne_francais=profil.get('moyenne_francais', 0),
        interet=profil.get('interet', ''),
        moyenne_annuelle_maths=profil.get('moyenne_annuelle_maths', 0),
        progression=profil.get('progression', 'stable'),
        nombre_annees_bon_niveau=profil.get('nombre_annees_bon_niveau', 0)
    )
    explication = backward_chaining(filiere, eleve)
    return explication


def calculer_potentiel(profil: dict):
    """Calcule le score de potentiel global de l'élève"""
    eleve = ProfilEleve(
        serie=profil.get('serie', ''),
        moyenne_maths=profil.get('moyenne_maths', 0),
        moyenne_physique=profil.get('moyenne_physique', 0),
        moyenne_svt=profil.get('moyenne_svt', 0),
        moyenne_francais=profil.get('moyenne_francais', 0),
        interet=profil.get('interet', ''),
        moyenne_annuelle_maths=profil.get('moyenne_annuelle_maths', 0),
        progression=profil.get('progression', 'stable'),
        nombre_annees_bon_niveau=profil.get('nombre_annees_bon_niveau', 0)
    )
    potentiel = evaluer_potentiel(eleve)
    return potentiel