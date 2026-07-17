import streamlit as st
import sys
import os
import base64
from PIL import Image

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from expert_system.engine import analyser_profil, expliquer_filiere, calculer_potentiel
from ml_model.model import predire_filieres
from database import sauvegarder_profil, initialiser_base

st.set_page_config(
    page_title="OrientBF - Orientation Scolaire Burkina Faso",
    page_icon="🎓",
    layout="wide"
)

initialiser_base()

with open("static/logo_bf.png", "rb") as f:
    logo_b64 = base64.b64encode(f.read()).decode()

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    * { font-family: 'Poppins', sans-serif; }
    .header-container {
        background: linear-gradient(135deg, #1B5E20 0%, #2E7D32 50%, #388E3C 100%);
        padding: 1.5rem;
        border-radius: 16px;
        text-align: center;
        box-shadow: 0 8px 32px rgba(27,94,32,0.3);
    }
    .header-title {
        color: white;
        font-size: 2rem;
        font-weight: 700;
        margin: 0;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 12px;
    }
    .header-subtitle { color: rgba(255,255,255,0.9); font-size: 0.95rem; margin-top: 0.3rem; }
    .header-badge {
        display: inline-block;
        background: rgba(255,255,255,0.2);
        color: white;
        padding: 0.2rem 0.8rem;
        border-radius: 20px;
        font-size: 0.78rem;
        margin-top: 0.5rem;
        border: 1px solid rgba(255,255,255,0.3);
    }
    .logo-circle {
        width: 50px;
        height: 50px;
        border-radius: 50%;
        object-fit: cover;
        border: 2px solid white;
        vertical-align: middle;
    }
    .section-title {
        color: #1B5E20;
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 0.8rem;
        padding-left: 0.8rem;
        border-left: 4px solid #2E7D32;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .result-card {
        padding: 1rem;
        border-radius: 12px;
        margin: 0.3rem 0;
        color: white;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    .card-gold   { background: linear-gradient(135deg, #f39c12 0%, #e67e22 100%); border-left: 5px solid #FFD700; }
    .card-silver { background: linear-gradient(135deg, #7f8c8d 0%, #95a5a6 100%); border-left: 5px solid #C0C0C0; }
    .card-bronze { background: linear-gradient(135deg, #a04000 0%, #c0392b 100%); border-left: 5px solid #CD7F32; }
    .card-rank    { font-size: 0.75rem; opacity: 0.9; margin-bottom: 0.2rem; }
    .card-filiere { font-size: 1rem; font-weight: 700; margin-bottom: 0.4rem; }
    .card-proba   { font-size: 0.8rem; opacity: 0.95; }
    .proba-bar  { background: rgba(255,255,255,0.3); border-radius: 10px; height: 6px; margin-top: 0.4rem; }
    .proba-fill { background: white; border-radius: 10px; height: 6px; }
    .stat-box {
        background: white;
        border-radius: 10px;
        padding: 0.8rem;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }
    .stat-value { font-size: 1.5rem; font-weight: 700; color: #1B5E20; }
    .stat-label { font-size: 0.75rem; color: #666; }
    .potentiel-box {
        border-radius: 12px;
        padding: 1rem 1.5rem;
        color: white;
        margin: 0.5rem 0;
        text-align: center;
    }
    .potentiel-score { font-size: 2.5rem; font-weight: 700; }
    .potentiel-niveau { font-size: 1rem; opacity: 0.9; margin-top: 0.3rem; }
    .alerte-box {
        background: linear-gradient(135deg, #FFF3E0 0%, #FFE0B2 100%);
        border-left: 4px solid #FF9800;
        border-radius: 8px;
        padding: 0.8rem 1.2rem;
        color: #E65100;
        font-size: 0.88rem;
        margin: 0.3rem 0;
    }
    .encouragement-box {
        background: linear-gradient(135deg, #E8F5E9 0%, #C8E6C9 100%);
        border-left: 4px solid #2E7D32;
        border-radius: 8px;
        padding: 0.8rem 1.2rem;
        color: #1B5E20;
        font-size: 0.88rem;
        margin: 0.3rem 0;
    }
    .justif-box {
        background: linear-gradient(135deg, #E8F5E9 0%, #C8E6C9 100%);
        border-left: 4px solid #2E7D32;
        border-radius: 8px;
        padding: 0.8rem 1.2rem;
        color: #1B5E20;
        font-size: 0.9rem;
        margin-bottom: 0.5rem;
    }
    .footer {
        text-align: center;
        color: #999;
        font-size: 0.75rem;
        margin-top: 1.5rem;
        padding: 0.8rem;
        border-top: 1px solid #eee;
    }
    .stButton > button {
        background: linear-gradient(135deg, #1B5E20 0%, #2E7D32 100%);
        color: white;
        border: none;
        border-radius: 10px;
        font-size: 1rem;
        font-weight: 600;
        width: 100%;
        transition: all 0.3s;
        box-shadow: 0 4px 15px rgba(27,94,32,0.3);
    }
    </style>
""", unsafe_allow_html=True)

# SVG images
eleve_svg = """
<svg width="28" height="28" viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg">
  <circle cx="32" cy="18" r="10" fill="#8D5524"/>
  <rect x="20" y="30" width="24" height="26" rx="4" fill="#1B5E20"/>
  <rect x="12" y="32" width="10" height="20" rx="4" fill="#8D5524"/>
  <rect x="42" y="32" width="10" height="20" rx="4" fill="#8D5524"/>
  <rect x="20" y="56" width="8" height="8" rx="3" fill="#5D4037"/>
  <rect x="36" y="56" width="8" height="8" rx="3" fill="#5D4037"/>
  <rect x="42" y="36" width="16" height="12" rx="3" fill="#FDD835"/>
  <line x1="45" y1="40" x2="55" y2="40" stroke="#795548" stroke-width="1.5"/>
  <line x1="45" y1="44" x2="55" y2="44" stroke="#795548" stroke-width="1.5"/>
</svg>"""

diplome_svg = """
<svg width="28" height="28" viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg">
  <rect x="8" y="10" width="48" height="38" rx="4" fill="#FFF8E1" stroke="#F9A825" stroke-width="2"/>
  <rect x="12" y="14" width="40" height="30" rx="3" fill="none" stroke="#FDD835" stroke-width="1" stroke-dasharray="3,2"/>
  <circle cx="32" cy="26" r="8" fill="#E53935"/>
  <polygon points="32,18 34,24 40,24 35,28 37,34 32,30 27,34 29,28 24,24 30,24" fill="#FDD835"/>
  <line x1="16" y1="40" x2="48" y2="40" stroke="#FDD835" stroke-width="1.5"/>
  <rect x="10" y="44" width="44" height="8" rx="4" fill="#FDD835"/>
</svg>"""

# Header
st.markdown(f"""
    <div class="header-container">
        <p class="header-title">
            <img src="data:image/png;base64,{logo_b64}" class="logo-circle">
            OrientBF
        </p>
        <p class="header-subtitle">Système Intelligent d'Orientation Scolaire et Professionnelle</p>
        <span class="header-badge">🇧🇫 Burkina Faso · Système Hybride Expert + IA</span>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Colonnes principales
col_form, col_result = st.columns([0.38, 0.62], gap="large")

with col_form:
    st.markdown(f'<p class="section-title">{eleve_svg} Votre Profil Scolaire</p>', unsafe_allow_html=True)

    serie = st.selectbox("Série du Baccalauréat", options=['C', 'D', 'A', 'B'])
    interet = st.selectbox("Domaine d'intérêt", options=[
        'technologie', 'sante', 'commerce',
        'droit', 'sciences_humaines', 'agronomie', 'arts'
    ])

    st.markdown("**📊 Notes au Baccalauréat**")
    moyenne_maths    = st.slider("Mathématiques",   0.0, 20.0, 12.0, 0.5)
    moyenne_physique = st.slider("Physique-Chimie", 0.0, 20.0, 12.0, 0.5)
    moyenne_svt      = st.slider("SVT",             0.0, 20.0, 12.0, 0.5)
    moyenne_francais = st.slider("Français",        0.0, 20.0, 12.0, 0.5)

    st.markdown("**📈 Parcours Scolaire (CP1 → Terminale)**")
    moyenne_annuelle_maths = st.slider(
        "Moyenne annuelle en Maths",
        0.0, 20.0, 12.0, 0.5,
        help="Votre moyenne en Maths sur toute votre scolarité"
    )
    progression = st.selectbox(
        "Votre progression générale",
        options=['amelioration', 'stable', 'baisse'],
        format_func=lambda x: {
            'amelioration': '📈 En amélioration',
            'stable':       '📊 Stable',
            'baisse':       '📉 En baisse'
        }[x]
    )
    nombre_annees_bon_niveau = st.slider(
        "Années à bon niveau (>= 12/20)",
        0, 13, 5,
        help="Nombre d'années scolaires où vous aviez >= 12/20 en Maths"
    )

    moyenne_generale = (moyenne_maths + moyenne_physique +
                        moyenne_svt + moyenne_francais) / 4

    mention = ("Excellent"   if moyenne_generale >= 16 else
               "Bien"         if moyenne_generale >= 14 else
               "Assez Bien"   if moyenne_generale >= 12 else
               "Passable"     if moyenne_generale >= 10 else
               "Insuffisant"  if moyenne_generale >= 5  else
               "Très Faible")

    s1, s2, s3 = st.columns(3)
    with s1:
        st.markdown(f'<div class="stat-box"><div class="stat-value">{serie}</div><div class="stat-label">Série</div></div>', unsafe_allow_html=True)
    with s2:
        st.markdown(f'<div class="stat-box"><div class="stat-value">{moyenne_generale:.1f}</div><div class="stat-label">Moy. Bac</div></div>', unsafe_allow_html=True)
    with s3:
        st.markdown(f'<div class="stat-box"><div class="stat-value" style="font-size:0.9rem">{mention}</div><div class="stat-label">Mention</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    analyser = st.button("🔍 Analyser mon profil", type="primary", use_container_width=True)

with col_result:
    st.markdown(f'<p class="section-title">{diplome_svg} Vos Recommandations</p>', unsafe_allow_html=True)

    if analyser:
        profil = {
            'serie':                    serie,
            'moyenne_maths':            moyenne_maths,
            'moyenne_physique':         moyenne_physique,
            'moyenne_svt':              moyenne_svt,
            'moyenne_francais':         moyenne_francais,
            'interet':                  interet,
            'moyenne_annuelle_maths':   moyenne_annuelle_maths,
            'progression':              progression,
            'nombre_annees_bon_iveau': nombre_annees_bon_niveau
        }

        with st.spinner("⏳ Analyse en cours..."):
            resultats_se = analyser_profil(profil)
            potentiel    = calculer_potentiel(profil)

        # SCORE DE POTENTIEL GLOBAL
        st.markdown('<p class="section-title">🎯 Score de Potentiel Global</p>', unsafe_allow_html=True)
        couleur_score = (
            "#1B5E20" if potentiel['score'] >= 14 else
            "#F57F17" if potentiel['score'] >= 10 else
            "#B71C1C"
        )
        st.markdown(f"""
            <div class="potentiel-box" style="background: {couleur_score};">
                <div class="potentiel-score">🎯 {potentiel['score']}/20</div>
                <div class="potentiel-niveau">{potentiel['niveau']}</div>
            </div>
        """, unsafe_allow_html=True)

        for alerte in potentiel['alertes']:
            st.markdown(f'<div class="alerte-box">{alerte}</div>', unsafe_allow_html=True)

        for enc in potentiel['encouragements']:
            st.markdown(f'<div class="encouragement-box">{enc}</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # RECOMMANDATIONS
        if not resultats_se:
            st.error("⚠️ Aucune filière trouvée. Vérifiez vos moyennes et votre série.")
        else:
            filieres_autorisees = []
            for r in resultats_se:
                filieres_autorisees.extend(r['filieres'])

            top3 = predire_filieres(profil, filieres_autorisees)

            st.success("✅ Analyse terminée avec succès !")
            sauvegarder_profil(profil, top3 if top3 else [])

            st.markdown('<p class="section-title">🏆 Top 3 Filières Recommandées</p>', unsafe_allow_html=True)

            configs = [
                ("🥇", "card-gold",   "1ère Recommandation"),
                ("🥈", "card-silver", "2ème Recommandation"),
                ("🥉", "card-bronze", "3ème Recommandation"),
            ]

            r1, r2, r3 = st.columns(3)
            cols = [r1, r2, r3]

            if top3:
                for i, r in enumerate(top3):
                    emoji, css, label = configs[i]
                    proba = r['probabilite']
                    with cols[i]:
                        st.markdown(f"""
                            <div class="result-card {css}">
                                <div class="card-rank">{emoji} {label}</div>
                                <div class="card-filiere">{r['filiere']}</div>
                                <div class="card-proba">Succès : <strong>{proba}%</strong></div>
                                <div class="proba-bar">
                                    <div class="proba-fill" style="width:{min(proba,100)}%"></div>
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
            else:
                for i, f in enumerate(filieres_autorisees[:3]):
                    emoji, css, label = configs[i]
                    with cols[i]:
                        st.markdown(f"""
                            <div class="result-card {css}">
                                <div class="card-rank">{emoji} {label}</div>
                                <div class="card-filiere">{f}</div>
                            </div>
                        """, unsafe_allow_html=True)

            # Forward Chaining
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<p class="section-title">📝 Justification (Forward Chaining)</p>', unsafe_allow_html=True)
            st.markdown(f'<div class="justif-box">💡 {resultats_se[0]["justification"]}</div>', unsafe_allow_html=True)

            # Backward Chaining
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<p class="section-title">🔎 Explication détaillée (Backward Chaining)</p>', unsafe_allow_html=True)

            filieres_a_expliquer = top3[:3] if top3 else [{'filiere': f} for f in filieres_autorisees[:3]]

            for r in filieres_a_expliquer:
                explication = expliquer_filiere(r['filiere'], profil)
                with st.expander(f"🔍 Pourquoi {explication['filiere']} ?"):
                    for condition in explication['explications']:
                        st.markdown(f"- {condition}")
                    st.markdown(f"**{explication['conclusion']}**")

    else:
        st.markdown("""
            <div style="text-align:center; padding:4rem; color:#999;">
                <div style="font-size:5rem;">🎓</div>
                <p style="font-size:1.1rem;">Remplissez votre profil et cliquez sur<br><strong>Analyser mon profil</strong></p>
            </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown("""
    <div class="footer">
        Groupe 8 · Ed2 · Système Expert Hybride · Burkina Faso 🇧🇫
    </div>
""", unsafe_allow_html=True)