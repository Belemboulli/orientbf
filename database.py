import config

def get_connection():
    """Retourne une connexion selon le type de BD choisi"""

    if config.DB_TYPE == 'mysql':
        import mysql.connector
        conn = mysql.connector.connect(**config.MYSQL_CONFIG)
        return conn

    elif config.DB_TYPE == 'postgresql':
        import psycopg2
        conn = psycopg2.connect(**config.POSTGRES_CONFIG)
        return conn

    else:
        raise ValueError(f"Type de BD inconnu : {config.DB_TYPE}")


def initialiser_base():
    """Crée la table des profils si elle n'existe pas"""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS profils_eleves (
            id               SERIAL PRIMARY KEY,
            serie            VARCHAR(5),
            moyenne_maths    FLOAT,
            moyenne_physique FLOAT,
            moyenne_svt      FLOAT,
            moyenne_francais FLOAT,
            interet          VARCHAR(50),
            recommandation1  VARCHAR(100),
            recommandation2  VARCHAR(100),
            recommandation3  VARCHAR(100),
            probabilite1     FLOAT,
            probabilite2     FLOAT,
            probabilite3     FLOAT,
            date_analyse     TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Base de données initialisée avec succès !")


def sauvegarder_profil(profil: dict, top3: list):
    """Sauvegarde le profil et les recommandations dans la BD"""

    conn = get_connection()
    cursor = conn.cursor()

    # Préparer les recommandations
    rec1   = str(top3[0]['filiere'])       if len(top3) > 0 else ''
    rec2   = str(top3[1]['filiere'])       if len(top3) > 1 else ''
    rec3   = str(top3[2]['filiere'])       if len(top3) > 2 else ''
    proba1 = float(top3[0]['probabilite']) if len(top3) > 0 else 0.0
    proba2 = float(top3[1]['probabilite']) if len(top3) > 1 else 0.0
    proba3 = float(top3[2]['probabilite']) if len(top3) > 2 else 0.0

    cursor.execute("""
        INSERT INTO profils_eleves (
            serie, moyenne_maths, moyenne_physique,
            moyenne_svt, moyenne_francais, interet,
            recommandation1, recommandation2, recommandation3,
            probabilite1, probabilite2, probabilite3
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        profil['serie'],
        float(profil['moyenne_maths']),
        float(profil['moyenne_physique']),
        float(profil['moyenne_svt']),
        float(profil['moyenne_francais']),
        profil['interet'],
        rec1, rec2, rec3,
        proba1, proba2, proba3
    ))

    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Profil sauvegardé avec succès !")

    conn = get_connection()
    cursor = conn.cursor()

    # Préparer les recommandations
    rec1 = top3[0]['filiere']      if len(top3) > 0 else ''
    rec2 = top3[1]['filiere']      if len(top3) > 1 else ''
    rec3 = top3[2]['filiere']      if len(top3) > 2 else ''
    proba1 = top3[0]['probabilite'] if len(top3) > 0 else 0
    proba2 = top3[1]['probabilite'] if len(top3) > 1 else 0
    proba3 = top3[2]['probabilite'] if len(top3) > 2 else 0

    cursor.execute("""
        INSERT INTO profils_eleves (
            serie, moyenne_maths, moyenne_physique,
            moyenne_svt, moyenne_francais, interet,
            recommandation1, recommandation2, recommandation3,
            probabilite1, probabilite2, probabilite3
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        profil['serie'],
        profil['moyenne_maths'],
        profil['moyenne_physique'],
        profil['moyenne_svt'],
        profil['moyenne_francais'],
        profil['interet'],
        rec1, rec2, rec3,
        proba1, proba2, proba3
    ))

    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Profil sauvegardé avec succès !")


def get_tous_profils():
    """Récupère tous les profils sauvegardés"""

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM profils_eleves ORDER BY date_analyse DESC")
    profils = cursor.fetchall()

    cursor.close()
    conn.close()

    return profils


if __name__ == '__main__':
    initialiser_base()