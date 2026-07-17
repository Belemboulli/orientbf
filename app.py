from expert_system.engine import analyser_profil
from ml_model.model import predire_filieres

def orientation_hybride(profil: dict):
    """
    Fusion Système Expert + Machine Learning
    
    Étape 1 : Le SE filtre les filières autorisées
    Étape 2 : Le ML classe les filières par probabilité
    Étape 3 : On retourne le Top 3 avec justification
    """

    print("\n" + "="*50)
    print("   SYSTÈME D'ORIENTATION HYBRIDE - BURKINA FASO")
    print("="*50)

    print("\n📋 PROFIL DE L'ÉLÈVE :")
    print(f"   Série         : {profil['serie']}")
    print(f"   Maths         : {profil['moyenne_maths']}/20")
    print(f"   Physique      : {profil['moyenne_physique']}/20")
    print(f"   SVT           : {profil['moyenne_svt']}/20")
    print(f"   Français      : {profil['moyenne_francais']}/20")
    print(f"   Intérêt       : {profil['interet']}")

    # ÉTAPE 1 : Système Expert filtre les filières
    print("\n🔍 ÉTAPE 1 - Système Expert (règles MENA)...")
    resultats_se = analyser_profil(profil)

    if not resultats_se:
        print("⚠️  Aucune filière trouvée par le système expert")
        print("   Conseil : Vérifiez votre série et vos moyennes")
        return

    # Collecter toutes les filières autorisées
    filieres_autorisees = []
    for r in resultats_se:
        filieres_autorisees.extend(r['filieres'])

    print(f"✅ Filières autorisées : {filieres_autorisees}")
    print(f"   Justification : {resultats_se[0]['justification']}")

    # ÉTAPE 2 : ML classe les filières par probabilité
    print("\n🤖 ÉTAPE 2 - Machine Learning (Random Forest)...")
    top3 = predire_filieres(profil, filieres_autorisees)

    # ÉTAPE 3 : Afficher le Top 3
    print("\n🎯 TOP 3 RECOMMANDATIONS :")
    print("-"*50)

    if not top3:
        print("⚠️  Le ML n'a pas pu classer les filières")
        print("   Voici les filières autorisées par ordre alphabétique :")
        for i, f in enumerate(filieres_autorisees[:3], 1):
            print(f"   {i}. {f}")
    else:
        medailles = ["🥇", "🥈", "🥉"]
        for i, r in enumerate(top3):
            print(f"\n   {medailles[i]} Rang {i+1} : {r['filiere']}")
            print(f"        Probabilité de succès : {r['probabilite']}%")

    print("\n" + "="*50)
    print("   Bonne chance dans votre orientation !")
    print("="*50 + "\n")


if __name__ == '__main__':

    # TEST 1 : Élève série C - technologie
    profil1 = {
        'serie':            'C',
        'moyenne_maths':    16,
        'moyenne_physique': 15,
        'moyenne_svt':      12,
        'moyenne_francais': 13,
        'interet':          'technologie'
    }
    orientation_hybride(profil1)

    # TEST 2 : Élève série D - santé
    profil2 = {
        'serie':            'D',
        'moyenne_maths':    13,
        'moyenne_physique': 12,
        'moyenne_svt':      15,
        'moyenne_francais': 14,
        'interet':          'sante'
    }
    orientation_hybride(profil2)