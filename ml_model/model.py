from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pandas as pd
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from data.donnees_eleves import generer_donnees

# Encodeurs globaux
le_serie = LabelEncoder()
le_interet = LabelEncoder()
le_filiere = LabelEncoder()

def preparer_donnees():
    """Prépare les données pour l'entraînement"""
    df = generer_donnees()

    df['serie_enc']   = le_serie.fit_transform(df['serie'])
    df['interet_enc'] = le_interet.fit_transform(df['interet'])
    df['filiere_enc'] = le_filiere.fit_transform(df['filiere_reussie'])

    # Calcul de la moyenne générale
    df['moyenne_generale'] = (
        df['moyenne_maths'] +
        df['moyenne_physique'] +
        df['moyenne_svt'] +
        df['moyenne_francais']
    ) / 4

    # Features enrichies
    X = df[[
        'serie_enc',
        'moyenne_maths',
        'moyenne_physique',
        'moyenne_svt',
        'moyenne_francais',
        'moyenne_generale',
        'interet_enc'
    ]]
    y = df['filiere_enc']

    return X, y


def entrainer_modele():
    """Entraîne le modèle Random Forest"""
    X, y = preparer_donnees()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    modele = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        random_state=42
    )
    modele.fit(X_train, y_train)

    predictions = modele.predict(X_test)
    precision = accuracy_score(y_test, predictions)
    print(f"Précision du modèle Random Forest : {precision * 100:.2f}%")

    return modele


def predire_filieres(profil: dict, filieres_autorisees: list):
    """Prédit et classe les filières par probabilité de succès"""
    modele = entrainer_modele()

    try:
        serie_enc   = le_serie.transform([profil['serie']])[0]
        interet_enc = le_interet.transform([profil['interet']])[0]
    except ValueError:
        return [{'filiere': str(f), 'probabilite': 0.0} for f in filieres_autorisees]

    X_nouveau = pd.DataFrame([{
        'serie_enc':        serie_enc,
        'moyenne_maths':    profil.get('moyenne_maths', 0),
        'moyenne_physique': profil.get('moyenne_physique', 0),
        'moyenne_svt':      profil.get('moyenne_svt', 0),
        'moyenne_francais': profil.get('moyenne_francais', 0),
        'moyenne_generale': (profil.get('moyenne_maths', 0) +
                             profil.get('moyenne_physique', 0) +
                             profil.get('moyenne_svt', 0) +
                             profil.get('moyenne_francais', 0)) / 4,
        'interet_enc':      interet_enc
    }])

    probas  = modele.predict_proba(X_nouveau)[0]
    classes = le_filiere.inverse_transform(range(len(probas)))

    resultats = []
    for filiere, proba in zip(classes, probas):
        if filiere in filieres_autorisees:
            resultats.append({
                'filiere':      str(filiere),
                'probabilite':  float(round(proba * 100, 2))
            })

    resultats.sort(key=lambda x: x['probabilite'], reverse=True)

    return resultats[:3]


if __name__ == '__main__':
    entrainer_modele()