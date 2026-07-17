import pandas as pd
import os

def generer_donnees():
    """Charge les vraies données du fichier Excel"""
    
    chemin = os.path.join(os.path.dirname(__file__), 'dataset_kaggle_adapte.csv.xls')
    df = pd.read_csv(chemin, encoding='utf-8-sig')

    # Renommer les colonnes
    df = df.rename(columns={
        'moy_maths':       'moyenne_maths',
        'moy_physique':    'moyenne_physique',
        'moy_svt':         'moyenne_svt',
        'moy_lettres':     'moyenne_francais',
        'filiere_choisie': 'filiere_reussie'
    })

    # Regrouper les 21 filières en 8 grandes catégories
    def regrouper_filiere(filiere):
        if filiere in ['Génie Informatique', 'Informatique Appliquée']:
            return 'Informatique & Technologie'
        elif filiere in ['Génie Civil', 'Génie Électrique']:
            return 'Génie & Ingénierie'
        elif filiere in ['Médecine', 'Pharmacie', 'Sciences Infirmières', 'Biochimie']:
            return 'Santé & Médecine'
        elif filiere in ['Comptabilité & Finance', 'Commerce International',
                         'Marketing', 'Gestion & Administration des Entreprises',
                         'Sciences Économiques']:
            return 'Commerce & Gestion'
        elif filiere in ['Mathématiques', 'Physique']:
            return 'Sciences Fondamentales'
        elif filiere in ['Agronomie / Développement Rural']:
            return 'Agronomie & Environnement'
        elif filiere in ['Droit', 'Sciences Humaines & Sociales',
                         'Histoire-Géographie', 'Philosophie',
                         'Lettres Modernes']:
            return 'Droit & Sciences Humaines'
        else:
            return 'Autres'

    df['filiere_reussie'] = df['filiere_reussie'].apply(regrouper_filiere)

    # Garder uniquement les colonnes utiles
    df = df[[
        'serie',
        'moyenne_maths',
        'moyenne_physique',
        'moyenne_svt',
        'moyenne_francais',
        'interet',
        'filiere_reussie',
        'reussite_5ans'
    ]]

    df = df.dropna()

    return df


if __name__ == '__main__':
    df = generer_donnees()
    print(df.head(10))
    print(f"\nTotal élèves : {len(df)}")
    print(f"\nFilières disponibles :\n{df['filiere_reussie'].value_counts()}")