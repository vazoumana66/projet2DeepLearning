import streamlit as st
import numpy as np, tensorflow as tf, cv2
from PIL import Image

st.set_page_config(page_title="Classification des fèves de cacao", layout="centered")
st.title("Classification intelligente des fèves de cacao")
st.caption("Prototype d'inférence : sélectionner un modèle de classification directe entraîné (M1–M5 ou M8).")
model_path=st.text_input("Chemin du modèle Keras", "artifacts/models/M1_CNN.keras")
classes=st.text_input("Noms des classes dans l'ordre d'entraînement", "category 1,category 2,category 3").split(",")
up=st.file_uploader("Charger une image JPG ou PNG", type=["jpg","jpeg","png"])
if up:
    im=Image.open(up).convert("RGB")
    st.image(im, caption="Image analysée", use_container_width=True)
    rgb=np.asarray(im.resize((128,128))).astype("float32")/255.
    u=(rgb*255).astype("uint8")
    hsv=cv2.cvtColor(u,cv2.COLOR_RGB2HSV); lab=cv2.cvtColor(u,cv2.COLOR_RGB2LAB)
    c1,c2=st.columns(2); c1.image(hsv,caption="HSV"); c2.image(lab,caption="CIELAB")
    try:
        model=tf.keras.models.load_model(model_path)
        probs=model.predict(rgb[None,...],verbose=0)[0]
        labels=classes[:len(probs)]
        if len(labels)!=len(probs): raise ValueError("Le nombre de classes renseigné ne correspond pas à la sortie du modèle.")
        i=int(np.argmax(probs)); st.success(f"Catégorie prédite : {labels[i].strip()}")
        st.bar_chart({labels[j].strip():float(probs[j]) for j in range(len(probs))})
    except Exception as e:
        st.error(f"Prédiction impossible : {e}")
