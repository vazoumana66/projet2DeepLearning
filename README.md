# Projet 2 — Classification intelligente des fèves de cacao

## Périmètre et fidélité à l'énoncé
Ce projet a été reconstruit à partir de `Projet 2.pdf` et du dataset `feve.zip` transmis. Les cinq notebooks fournis (02, 03, 04, 05, 08) ont été consultés. Ils dépendaient de modules externes absents (`utils_cacao.py`, `modeles_cacao.py`) et de résultats intermédiaires non fournis. Pour éviter de fabriquer ces dépendances, les notebooks ont été réécrits avec le code nécessaire directement intégré.

Le dataset fourni contient 4 470 fichiers image répartis dans trois dossiers : category 1 (1 917), category 2 (1 675), category 3 (878). Ces effectifs proviennent du comptage des fichiers présents dans l'archive ; les contrôles de lisibilité et de doublons sont recalculés par le notebook 01.

## Ordre recommandé
1. `01_Exploration.ipynb` — inventaire, distribution, exemples, dimensions, corruptions et doublons (§5).
2. `02_Pretraitement.ipynb` — redimensionnement, normalisation, RGB/HSV/LAB, histogrammes et augmentation (§6).
3. `03_Extraction.ipynb` — statistiques, histogrammes, GLCM, LBP, Gabor, HOG ; export CSV (§7).
4. `04_Machine_Learning.ipynb` — KNN, SVM, Random Forest, XGBoost si installé ; E1, E2, E3, E5, E6, E7 ; couleur/texture/fusion (§8).
5. `05_Deep_Learning_M1_M5.ipynb` — CNN, ResNet50, EfficientNetB0, multi-échelle, CNN-Transformer (§9).
6. `06_Deep_Learning_M6_M8.ipynb` — Siamese CNN, Siamese CNN-Transformer et hybride neuro-flou compact (§9).
7. `07_Ablation.ipynb` — variantes A1 à A7 sur la même partition (§10).
8. `08_Evaluation_Application.ipynb` — synthèse, matrices, ROC, PCA, importance des variables et génération de l'application (§11–14).

## Autonomie
Chaque notebook relit le dataset brut et embarque ses propres fonctions nécessaires ; il ne dépend pas d'un module Python `uc` ou `modeles_cacao`. Le notebook 04 recalcule les caractéristiques si le CSV du notebook 03 n'existe pas. Les résultats sont sauvegardés dans `artifacts/`.

## Exécution sur Google Colab (notebooks 04 → 08)
1. Ouvrir Colab → *Fichier → Ouvrir un notebook → GitHub* → `vazoumana66/projet2DeepLearning`.
2. Pour 05, 06 et 07 : *Exécution → Modifier le type d'exécution → GPU T4*.
3. *Exécution → Tout exécuter*. La première cellule clone le dépôt et monte Google Drive (autoriser l'accès).

Rien à installer : toutes les bibliothèques sont déjà présentes sur Colab (ne pas lancer `pip install -r requirements.txt` sur Colab, cela réinstalle TensorFlow). Les résultats sont écrits dans `MyDrive/projet2DeepLearning_artifacts/` et relus par les notebooks suivants. Lancer les notebooks dans l'ordre : 04, 05, 06, 07, puis 08.

Durées mesurées sur 2 cœurs CPU (équivalent Colab) : 04 ≈ 2 min d'extraction des caractéristiques (première exécution uniquement, ensuite lues depuis `features.parquet`) + ≈ 27 min de validation croisée ; avec le GPU, XGBoost est nettement plus rapide. Mettre `N_FOLDS = 3` dans le 04 divise ce temps par deux environ.

## Installation locale
Python 3.10 à 3.12. Depuis ce dossier :
```bash
python -m venv .venv
# Windows : .venv\Scripts\activate
# Linux/macOS :
source .venv/bin/activate
pip install -r requirements.txt
```
Puis ouvrir les notebooks avec Jupyter. En local, les résultats vont dans `notebooks/artifacts/`. ResNet50/EfficientNet téléchargent les poids ImageNet à la première exécution. XGBoost est optionnel ; s'il est absent, il est explicitement signalé comme non exécuté.

## Reproductibilité et précautions
- Graine aléatoire fixée à 42.
- Partition train/test stratifiée 80/20.
- Le test est réservé à l'évaluation finale dans le notebook ML ; les notebooks DL évaluent leur partition de test commune.
- Les transformations de mise à l'échelle sont intégrées dans les pipelines ML.
- L'archive ne fournit pas d'identifiant de fève/groupe. Il est donc impossible de garantir une séparation par fève si plusieurs images sont des prises de vue de la même fève. Cette limite est signalée plutôt que de prétendre appliquer un group split non justifié.
- Les expériences DL et d'ablation sont coûteuses. Elles utilisent des configurations raisonnables de démonstration (epochs limités) ; augmenter `EPOCHS` pour les expériences finales et consigner le matériel utilisé.
- Les sept variantes d'ablation sont implémentées. Les têtes neuro-floues sont des approximations différentiables compactes, pas un système ANFIS Sugeno complet à règles linguistiques explicites. Cette limite doit figurer dans le rapport.
- Grad-CAM n'est pas généré automatiquement car la dernière couche convolutionnelle varie selon les architectures ; le notebook fournit l'analyse d'importance des variables et documente cette limite. Pour satisfaire strictement le choix de deux méthodes d'interprétabilité, compléter Grad-CAM sur le modèle CNN retenu ou expliciter SHAP si installé.

## Application
Après entraînement et sauvegarde d'un modèle Keras, exécuter le notebook 08 pour générer `app.py` (sur Colab, il est écrit dans le dossier Drive des artifacts), puis :
```bash
streamlit run app.py
```
Dans l'application, choisir le chemin du fichier `.keras` réellement entraîné. Les noms de classes doivent respecter l'ordre appris par l'encodeur ; l'application demande de les renseigner. Le modèle M6/M7 basé sur paires et centroïdes n'est pas directement compatible avec l'application softmax ; sélectionner un modèle de classification directe (M1–M5 ou M8).

## Ce qui n'est volontairement pas fourni
Aucun score, matrice, interprétation quantitative ou conclusion comparative n'est pré-rempli. Ils doivent provenir de l'exécution réelle des notebooks sur le jeu de données. Le PDF donne un exemple de probabilités explicitement fictif : il n'est jamais réutilisé comme résultat.


## État de validation
Consulter `RAPPORT_VALIDATION_TECHNIQUE.md` : il distingue les notebooks réellement exécutés, les essais sur sous-échantillon, les corrections appliquées et les notebooks qui restent à exécuter dans un environnement TensorFlow. Aucune garantie d'exécution intégrale n'est revendiquée pour les huit notebooks à ce stade.
