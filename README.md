# Classification des fèves de cacao

Classification automatique de fèves de cacao en trois catégories à partir d'images, par descripteurs de couleur et de texture et par apprentissage profond.

## Données

4 470 images réparties en trois catégories : 1 917, 1 675 et 878. Partition stratifiée de 80 % pour l'entraînement et 20 % pour le test.

## Méthode

1. **Prétraitement** : normalisation, espaces de couleur RGB, HSV et LAB.
2. **Caractéristiques** : statistiques de couleur, histogrammes, GLCM, LBP, Gabor, HOG.
3. **Modèles classiques** : KNN, SVM, Random Forest et XGBoost, sélectionnés par validation croisée.
4. **Apprentissage profond** : huit architectures, du CNN au Transformer hybride.
5. **Ablation** : sept variantes pour mesurer l'apport de chaque composant.

## Résultats

F1 macro sur les 894 images de test.

| Modèle | F1 macro |
|---|---|
| **SVM, couleur et texture** | **0,982** |
| ResNet50 | 0,931 |
| EfficientNetB0 | 0,919 |
| CNN | 0,866 |
| CNN-Transformer | 0,863 |
| CNN siamois | 0,859 |
| CNN-Transformer siamois | 0,854 |
| CNN-Transformer neuro-flou | 0,818 |
| CNN multi-échelle | 0,740 |

Le SVM, retenu par validation croisée, atteint une exactitude de 97,9 % et dépasse toutes les architectures profondes testées.

**Limite** : le jeu de données n'identifie pas les fèves. Des images d'une même fève peuvent figurer dans l'entraînement et dans le test.

## Notebooks

| Notebook | Contenu |
|---|---|
| `01_Exploration` | Distribution, dimensions, contrôle qualité |
| `02_Prétraitement` | Normalisation, espaces de couleur, augmentation |
| `03_Extraction` | Descripteurs de couleur et de texture |
| `04_Machine_Learning` | Modèles classiques et sélection |
| `05_Deep_Learning` | CNN, ResNet50, EfficientNetB0, CNN-Transformer |
| `06_Deep_Learning` | Réseaux siamois et neuro-flou |
| `07_Ablation` | Étude d'ablation |
| `08_Evaluation` | Synthèse et interprétabilité |

## Utilisation

```bash
git clone https://github.com/vazoumana66/projet2DeepLearning.git
cd projet2DeepLearning
pip install -r requirements.txt
jupyter notebook notebooks/
```

Un GPU est conseillé pour les notebooks 05 à 07, exécutables sur Google Colab.

## Contexte

Projet de Deep Learning, Master 2 Data Science & IA, Université Félix Houphouët-Boigny.

**Auteur** : KANTE Vazoumana
