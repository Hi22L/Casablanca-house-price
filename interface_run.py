import streamlit as st
import pandas as pd
import joblib

# Charger le modèle (assure-toi que house_price_model.joblib est dans le même dossier)
model = joblib.load("house_price_model.joblib")

st.title("Prédiction du prix des appartements à Casablanca")

st.markdown("""
Remplissez les informations ci-dessous pour prédire le prix.
""")

# Formulaire
with st.form(key='prediction_form'):
    type_appart = st.selectbox("Type de bien", ["Appartement", "Studio", "Duplex", "Penthouse"])
    surface = st.number_input("Surface (m²)", min_value=1.0, value=91.0)
    chambres = st.number_input("Nombre de chambres", min_value=0, value=2)
    sdb = st.number_input("Nombre de salles de bain", min_value=0, value=2)
    etage = st.number_input("Étage", min_value=0, value=1)
    has_garage = st.checkbox("Garage")
    has_piscine = st.checkbox("Piscine")
    has_ascenseur = st.checkbox("Ascenseur")
    is_meuble = st.checkbox("Meublé")
    submit_button = st.form_submit_button("Prédire")

# Quand on clique sur Envoyer
if submit_button:
    input_data = pd.DataFrame({
        'surface_m2': [surface],
        'n_chambres': [chambres],
        'n_sdb': [sdb],
        'etage': [etage],
        'has_garage': [1 if has_garage else 0],
        'has_piscine': [1 if has_piscine else 0],
        'has_ascenseur': [1 if has_ascenseur else 0],
        'is_meuble': [1 if is_meuble else 0]
    })

    prediction = model.predict(input_data)[0]
    st.success(f"Le prix estimé est : {prediction:,.0f} DH")
