class ProfilEleve:
    """Profil complet de l'élève"""
    def __init__(self, serie, moyenne_maths=0, moyenne_physique=0,
                 moyenne_svt=0, moyenne_francais=0, interet='',
                 moyenne_annuelle_maths=0, progression='stable',
                 nombre_annees_bon_niveau=0):
        self.serie = serie
        self.moyenne_maths = moyenne_maths
        self.moyenne_physique = moyenne_physique
        self.moyenne_svt = moyenne_svt
        self.moyenne_francais = moyenne_francais
        self.interet = interet
        self.moyenne_annuelle_maths = moyenne_annuelle_maths
        self.progression = progression
        self.nombre_annees_bon_niveau = nombre_annees_bon_niveau


# ============================================================
# FORWARD CHAINING
# ============================================================
def evaluer_regles(profil: ProfilEleve):
    """Moteur de règles - Forward Chaining"""
    resultats = []

    # RÈGLE 1 : Informatique & Technologie
    if (profil.serie == 'C' and
        profil.moyenne_maths >= 12 and
        profil.moyenne_physique >= 11 and
        profil.interet == 'technologie'):
        resultats.append({
            'filieres': ['Informatique & Technologie'],
            'justification': 'Série C avec bonnes notes en Maths/Physique et intérêt technologie'
        })

    # RÈGLE 2 : Génie & Ingénierie
    if (profil.serie == 'C' and
        profil.moyenne_maths >= 12 and
        profil.moyenne_physique >= 12 and
        profil.interet in ['technologie', 'sante']):
        resultats.append({
            'filieres': ['Génie & Ingénierie'],
            'justification': 'Série C avec excellentes notes en Maths/Physique'
        })

    # RÈGLE 3 : Santé & Médecine
    if (profil.serie in ['C', 'D'] and
        profil.moyenne_svt >= 12 and
        profil.interet == 'sante'):
        resultats.append({
            'filieres': ['Santé & Médecine'],
            'justification': 'Bonne moyenne en SVT avec intérêt santé'
        })

    # RÈGLE 4 : Commerce & Gestion
    if (profil.interet in ['commerce', 'technologie'] and
        profil.moyenne_francais >= 10):
        resultats.append({
            'filieres': ['Commerce & Gestion'],
            'justification': 'Intérêt commerce avec bon niveau général'
        })

    # RÈGLE 5 : Droit & Sciences Humaines
    if (profil.serie == 'A' and
        profil.moyenne_francais >= 12 and
        profil.interet in ['droit', 'sciences_humaines']):
        resultats.append({
            'filieres': ['Droit & Sciences Humaines'],
            'justification': 'Série A avec bon niveau en Français'
        })

    # RÈGLE 6 : Sciences Fondamentales
    if (profil.serie == 'C' and
        profil.moyenne_maths >= 14):
        resultats.append({
            'filieres': ['Sciences Fondamentales'],
            'justification': 'Série C avec excellent niveau en Maths'
        })

    # RÈGLE 7 : Agronomie & Environnement
    if (profil.serie == 'D' and
        profil.moyenne_svt >= 12 and
        profil.interet in ['sante', 'agronomie']):
        resultats.append({
            'filieres': ['Agronomie & Environnement'],
            'justification': 'Série D avec bonnes notes en SVT'
        })

    # CAS SPÉCIAL 1 : Bon parcours scientifique malgré échec Maths au bac
    if (profil.moyenne_maths < 12 and
        profil.moyenne_annuelle_maths >= 14 and
        profil.nombre_annees_bon_niveau >= 3 and
        profil.interet == 'technologie'):
        resultats.append({
            'filieres': ['Informatique & Technologie', 'Génie & Ingénierie'],
            'justification': f'⚠️ Note Maths au Bac insuffisante MAIS {profil.nombre_annees_bon_niveau} années de bon niveau prouvent votre potentiel scientifique réel'
        })

    # CAS SPÉCIAL 2 : Bon parcours SVT malgré échec au bac
    if (profil.moyenne_svt < 12 and
        profil.moyenne_annuelle_maths >= 13 and
        profil.nombre_annees_bon_niveau >= 3 and
        profil.interet == 'sante'):
        resultats.append({
            'filieres': ['Santé & Médecine'],
            'justification': f'⚠️ Note au Bac insuffisante MAIS parcours solide de {profil.nombre_annees_bon_niveau} années confirme le potentiel'
        })

    # CAS SPÉCIAL 3 : Progression en amélioration
    if (profil.progression == 'amelioration' and
        profil.moyenne_annuelle_maths >= 12 and
        profil.interet in ['technologie', 'sante']):
        resultats.append({
            'filieres': ['Sciences Fondamentales'],
            'justification': '📈 Progression constante — potentiel en croissance confirmé'
        })

    return resultats


# ============================================================
# SCORE DE POTENTIEL GLOBAL
# ============================================================
def evaluer_potentiel(profil: ProfilEleve):
    """Calcule le potentiel réel de l'élève"""
    score_potentiel = 0
    alertes = []
    encouragements = []

    # 1. Notes du Bac (40%)
    score_bac = (
        profil.moyenne_maths * 0.4 +
        profil.moyenne_physique * 0.3 +
        profil.moyenne_svt * 0.2 +
        profil.moyenne_francais * 0.1
    )
    score_potentiel += score_bac * 0.40

    # 2. Moyenne annuelle (35%)
    if profil.moyenne_annuelle_maths > 0:
        score_potentiel += profil.moyenne_annuelle_maths * 0.35
    else:
        score_potentiel += score_bac * 0.35

    # 3. Progression (15%)
    if profil.progression == 'amelioration':
        score_potentiel += 15 * 0.15
        encouragements.append("📈 Votre progression constante montre un potentiel réel et croissant")
    elif profil.progression == 'stable':
        score_potentiel += 12 * 0.15
        encouragements.append("📊 Votre niveau stable montre une bonne maîtrise")
    else:
        score_potentiel += 8 * 0.15
        alertes.append("📉 Une légère baisse de niveau a été détectée — effort supplémentaire recommandé")

    # 4. Intérêt (10%)
    if profil.interet in ['technologie', 'sante', 'agronomie']:
        score_potentiel += 15 * 0.10
        encouragements.append(f"💡 Votre passion pour {profil.interet} est un atout majeur")
    else:
        score_potentiel += 12 * 0.10

    # CAS SPÉCIAL : Bon parcours mais échec au bac
    echec_bac_maths = profil.moyenne_maths < 12
    bon_parcours    = profil.moyenne_annuelle_maths >= 14

    if echec_bac_maths and bon_parcours:
        score_potentiel += 3
        alertes.append(
            f"⚠️ Votre note en Maths au Bac est insuffisante MAIS votre parcours de "
            f"{profil.nombre_annees_bon_niveau} années à bon niveau prouve votre potentiel réel"
        )
        encouragements.append(
            "✅ Avec du travail supplémentaire, la filière scientifique reste accessible"
        )

    if profil.nombre_annees_bon_niveau >= 5:
        score_potentiel += 2
        encouragements.append(
            f"🌟 {profil.nombre_annees_bon_niveau} années à bon niveau — parcours exceptionnel !"
        )

    return {
        'score':          round(min(score_potentiel, 20), 2),
        'alertes':        alertes,
        'encouragements': encouragements,
        'eligible':       score_potentiel >= 10,
        'niveau':         (
            "Excellent"    if score_potentiel >= 16 else
            "Bon"          if score_potentiel >= 14 else
            "Satisfaisant" if score_potentiel >= 12 else
            "Passable"     if score_potentiel >= 10 else
            "Insuffisant"
        )
    }


# ============================================================
# BACKWARD CHAINING
# ============================================================
def backward_chaining(filiere: str, profil: ProfilEleve):
    """Explique pourquoi une filière est recommandée"""

    explications = []
    conditions_ok = True

    if filiere == 'Informatique & Technologie':
        conditions = [
            ('Série C',             profil.serie == 'C',                f"Série actuelle : {profil.serie}"),
            ('Maths >= 12',         profil.moyenne_maths >= 12,         f"Maths : {profil.moyenne_maths}/20"),
            ('Physique >= 11',      profil.moyenne_physique >= 11,      f"Physique : {profil.moyenne_physique}/20"),
            ('Intérêt technologie', profil.interet == 'technologie',    f"Intérêt : {profil.interet}"),
        ]
    elif filiere == 'Génie & Ingénierie':
        conditions = [
            ('Série C',             profil.serie == 'C',                f"Série actuelle : {profil.serie}"),
            ('Maths >= 12',         profil.moyenne_maths >= 12,         f"Maths : {profil.moyenne_maths}/20"),
            ('Physique >= 12',      profil.moyenne_physique >= 12,      f"Physique : {profil.moyenne_physique}/20"),
            ('Intérêt tech/santé',  profil.interet in ['technologie', 'sante'], f"Intérêt : {profil.interet}"),
        ]
    elif filiere == 'Santé & Médecine':
        conditions = [
            ('Série C ou D',        profil.serie in ['C', 'D'],         f"Série actuelle : {profil.serie}"),
            ('SVT >= 12',           profil.moyenne_svt >= 12,           f"SVT : {profil.moyenne_svt}/20"),
            ('Intérêt santé',       profil.interet == 'sante',          f"Intérêt : {profil.interet}"),
        ]
    elif filiere == 'Commerce & Gestion':
        conditions = [
            ('Intérêt commerce',    profil.interet in ['commerce', 'technologie'], f"Intérêt : {profil.interet}"),
            ('Français >= 10',      profil.moyenne_francais >= 10,      f"Français : {profil.moyenne_francais}/20"),
        ]
    elif filiere == 'Droit & Sciences Humaines':
        conditions = [
            ('Série A',             profil.serie == 'A',                f"Série actuelle : {profil.serie}"),
            ('Français >= 12',      profil.moyenne_francais >= 12,      f"Français : {profil.moyenne_francais}/20"),
            ('Intérêt droit',       profil.interet in ['droit', 'sciences_humaines'], f"Intérêt : {profil.interet}"),
        ]
    elif filiere == 'Sciences Fondamentales':
        conditions = [
            ('Série C',             profil.serie == 'C',                f"Série actuelle : {profil.serie}"),
            ('Maths >= 14',         profil.moyenne_maths >= 14,         f"Maths : {profil.moyenne_maths}/20"),
        ]
    elif filiere == 'Agronomie & Environnement':
        conditions = [
            ('Série D',             profil.serie == 'D',                f"Série actuelle : {profil.serie}"),
            ('SVT >= 12',           profil.moyenne_svt >= 12,           f"SVT : {profil.moyenne_svt}/20"),
            ('Intérêt agro/santé',  profil.interet in ['sante', 'agronomie'], f"Intérêt : {profil.interet}"),
        ]
    else:
        return {
            'filiere': filiere,
            'explications': [],
            'conclusion': 'Filière recommandée via analyse du potentiel global'
        }

    for condition, resultat, valeur in conditions:
        statut = '✅' if resultat else '❌'
        if not resultat:
            conditions_ok = False
        explications.append(f"{statut} {condition} → {valeur}")

    conclusion = (
        f"✅ {filiere} est recommandée car toutes les conditions sont remplies."
        if conditions_ok else
        f"⚠️ {filiere} est accessible via votre potentiel global malgré certaines conditions non remplies au bac."
    )

    return {
        'filiere':      filiere,
        'explications': explications,
        'conclusion':   conclusion
    }