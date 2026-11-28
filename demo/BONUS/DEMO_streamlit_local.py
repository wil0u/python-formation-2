"""Depuis la racine : python -m streamlit run demo/BONUS/DEMO_streamlit_local.py --server.port 8501 --server.address 0.0.0.0
Codespaces : onglet Ports, 8501, Ouvrir dans le navigateur.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

st.title('Iris : une prédiction avec quatre mesures')
st.caption('Démonstration pédagogique sur les données d’entraînement, sans évaluation du modèle.')
iris = load_iris()
colonnes = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
X = pd.DataFrame(iris.data, columns=colonnes)
valeurs = [
    st.sidebar.slider('Longueur du sépale (cm)', 4.3, 7.9, 5.4),
    st.sidebar.slider('Largeur du sépale (cm)', 2.0, 4.4, 3.4),
    st.sidebar.slider('Longueur du pétale (cm)', 1.0, 6.9, 1.3),
    st.sidebar.slider('Largeur du pétale (cm)', 0.1, 2.5, 0.2),
]
entree = pd.DataFrame([valeurs], columns=colonnes)
modele = RandomForestClassifier(random_state=42)
modele.fit(X, iris.target)
prediction = modele.predict(entree)[0]
probabilites = modele.predict_proba(entree)[0]
st.subheader('Mesures choisies')
st.dataframe(entree, width='stretch')
st.write('Espèce prédite :', iris.target_names[prediction])
fig = px.bar(x=iris.target_names, y=probabilites,
             labels={'x': 'Espèce', 'y': 'Proportion de votes des arbres'},
             title='Sortie du modèle pour les mesures choisies', range_y=[0, 1])
st.plotly_chart(fig, width='stretch')
