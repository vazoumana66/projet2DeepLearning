# Classification des fèves de cacao

Reconnaissance de trois catégories de fèves à partir de 4 470 images, par descripteurs de couleur et de texture et par apprentissage profond.

📓 [Notebooks](notebooks) · 💻 [Application](app.py) · 📄 [Sujet](docs/sujet.pdf)

## Résultats

| Modèle | F1 macro |
| --- | --- |
| **SVM, couleur et texture** | **0,982** |
| ResNet50 | 0,931 |
| EfficientNetB0 | 0,919 |
| CNN | 0,866 |
| CNN-Transformer | 0,863 |
| CNN siamois | 0,859 |
| CNN-Transformer siamois | 0,854 |
| CNN-Transformer neuro-flou | 0,818 |
| CNN multi-échelle | 0,740 |

Scores sur 894 images de test. Le SVM, choisi par validation croisée, dépasse toutes les architectures profondes. Les fèves n'étant pas identifiées, des images d'une même fève peuvent figurer dans l'entraînement et dans le test.

## Démarche

1. [Exploration](notebooks/01_Exploration.ipynb) et [prétraitement](notebooks/02_Pr%C3%A9traitement.ipynb) des images
2. [Extraction](notebooks/03_Extraction.ipynb) des descripteurs de couleur et de texture
3. [Modèles classiques](notebooks/04_Machine_Learning.ipynb) : KNN, SVM, Random Forest, XGBoost
4. Apprentissage profond : [CNN et Transformer](notebooks/05_Deep_Learning.ipynb), [réseaux siamois et neuro-flou](notebooks/06_Deep_Learning.ipynb)
5. [Étude d'ablation](notebooks/07_Ablation.ipynb) et [évaluation](notebooks/08_Evaluation.ipynb)

## Utilisation

```bash
pip install -r requirements.txt
jupyter notebook notebooks/
```

Un GPU est conseillé pour les notebooks 05 à 07.

## Outils

Python · scikit-learn · TensorFlow · OpenCV · Streamlit

## Auteur

KANTE Vazoumana  
Master 2 Data Science & IA, Université Félix Houphouët-Boigny
