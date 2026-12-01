import streamlit as st
import numpy as np, tensorflow as tf, cv2
from PIL import Image

@tf.keras.utils.register_keras_serializable(package='cacao')
class GaussianMembership(tf.keras.layers.Layer):   # couche neuro-floue de M8
    def call(self, inputs):
        c, w = inputs
        mu = tf.exp(-tf.square(c) / (2 * tf.square(w) + 1e-5))
        return mu / (tf.reduce_sum(mu, axis=1, keepdims=True) + 1e-7)

st.set_page_config(page_title="Classification des fèves de cacao", layout="centered")
st.title("Classification intelligente des fèves de cacao")
st.caption("Sélectionner un modèle de classification directe entraîné (M1–M5 ou M8).")
model_path = st.text_input("Chemin du modèle Keras", "artifacts/models/M1_CNN.keras")
classes = [c.strip() for c in st.text_input("Classes dans l'ordre d'entraînement", "category 1,category 2,category 3").split(",")]
up = st.file_uploader("Image de fève (JPG ou PNG)", type=["jpg", "jpeg", "png"])

@st.cache_resource
def get_model(p):
    return tf.keras.models.load_model(p)

if up:
    im = Image.open(up).convert("RGB"); st.image(im, caption="Image analysée", use_container_width=True)
    rgb = np.asarray(im.resize((128, 128))).astype("float32") / 255.
    u = (rgb * 255).astype("uint8")
    c1, c2 = st.columns(2)
    c1.image(cv2.cvtColor(u, cv2.COLOR_RGB2HSV), caption="HSV"); c2.image(cv2.cvtColor(u, cv2.COLOR_RGB2LAB), caption="CIELAB")
    try:
        probs = get_model(model_path).predict(rgb[None, ...], verbose=0)[0]
        if len(classes) != len(probs):
            raise ValueError("Le nombre de classes renseigné ne correspond pas à la sortie du modèle.")
        i = int(np.argmax(probs)); st.success(f"Catégorie prédite : {classes[i]}")
        st.bar_chart({classes[j]: float(probs[j]) for j in range(len(probs))})
    except Exception as e:
        st.error(f"Prédiction impossible : {e}")
