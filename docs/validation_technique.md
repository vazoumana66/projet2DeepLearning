# Rapport de validation technique — version remise

Date de vérification : 30 novembre 2026.

## Résultats réellement obtenus

| Notebook | Vérification | Résultat |
|---|---|---|
| 01 — Exploration | Exécution complète sur le dataset fourni (4 470 fichiers) | **Réussie** |
| 02 — Prétraitement | Exécution complète sur le dataset fourni | **Réussie** |
| 03 — Extraction | Exécution de contrôle sur un sous-échantillon de 10 images par classe | **Réussie** ; l'exécution complète a dépassé la fenêtre de temps disponible |
| 04 — Machine Learning | Exécution complète (4 470 images, 52 configurations, CV 5 plis) sur 2 cœurs CPU | **Réussie** — ≈ 2 min d'extraction + 26,6 min de CV |
| 05 — Deep Learning M1–M5 | Exécution complète en mode test (1 époque, images 64 px, sans poids ImageNet faute d'accès réseau) | **Chemin d'exécution validé** ; entraînement final à lancer sur Colab GPU |
| 06 — Deep Learning M6–M8 | Exécution complète en mode test (2 000 paires, 1 époque) ; M8 sauvegardé puis rechargé | **Chemin d'exécution validé** |
| 07 — Ablation | Exécution complète A1–A7 en mode test | **Chemin d'exécution validé** |
| 08 — Évaluation et application | Exécution complète sur les résultats des tests ci-dessus ; `app.py` généré | **Chemin d'exécution validé** |

Les scores obtenus en mode test (1 époque) n'ont aucune valeur expérimentale et ne sont pas rapportés.

## Corrections de la version Colab (30/11/2026)

- `find_dataset()` parcourait tout le disque (`/`) quand le dataset n'était pas à côté du notebook : blocage sur Colab. Recherche limitée aux emplacements connus.
- 04 : extraction identique au notebook 03 (écart relatif < 1e-4) mais ≈ 5 fois plus rapide et parallélisée ; cache `features.parquet` (47 Mo au lieu de 170 Mo) ; texture seule évaluée une fois (elle ne dépend pas de l'espace couleur) ; SVM sans `probability=True` ; XGBoost `max_bin=64` (≈ 4 fois plus rapide, score inchangé) et GPU automatique ; seule la configuration retenue est réentraînée.
- 05 : `train_test_split` non importé (erreur). Couches `Lambda` remplacées par `Rescaling` pour que M2/M3 se rechargent.
- 06/07 : les paires siamoises copiaient les images (≈ 19 Go de RAM) ; elles sont désormais construites lot par lot. Paires de validation tirées des seules images de validation.
- 07 : `make_encoder` et `pair_data` non définis (erreur) ; A7 sans pooling avant l'attention (3 721 positions, mémoire saturée) : pooling ajouté comme dans M8.
- 08 : variable `all_dl` non définie (erreur) ; sélection du modèle final sur la validation (`val_f1_macro`) et non sur le test ; noms de fichiers des modèles unifiés.
- Partition commune à 05–08 : validation stratifiée (20 % du train) tirée une seule fois.

## Contrôles transversaux

- Les cellules Python des huit notebooks passent l'analyse syntaxique (`ast.parse`).
- Les notebooks 01 et 02 ont été exécutés sans erreur sur le jeu de données complet dans l'environnement disponible.
- Le notebook 03 a été exécuté avec succès sur un échantillon réduit (10 images par classe), ce qui valide le chemin de calcul des descripteurs, mais pas le temps d'exécution complet sur 4 470 images.
- Le défaut XGBoost rencontré pendant l'essai du notebook 04 a été identifié : XGBoost exige des étiquettes entières contiguës. Le notebook encode maintenant les étiquettes en entiers pour tous les modèles puis les reconvertit avant le calcul des métriques.
- Les notebooks 05 à 08 ont été exécutés de bout en bout en mode test (TensorFlow 2.22, CPU), sans accès aux poids ImageNet : ils valident le chemin d'exécution, la sauvegarde et le rechargement des modèles, pas les performances.

## Limites qui restent à lever avant de considérer la validation comme complète

1. Exécuter intégralement le notebook 03 sur les 4 470 images (le notebook 04 recalcule de toute façon les mêmes caractéristiques si besoin).
2. Entraîner 05, 06 et 07 avec les paramètres finaux (époques complètes, poids ImageNet) sur Colab GPU, puis exécuter 08.
3. Vérifier sur le modèle réellement retenu le comportement de l'application Streamlit avec une image externe.

## Transparence scientifique

Aucun score de classification n'est annoncé comme résultat obtenu dans ce rapport. Les essais sur sous-échantillon sont uniquement des tests techniques de chemin d'exécution et ne constituent pas des résultats expérimentaux du projet. Les architectures neuro-floues implémentées sont décrites dans les notebooks comme des approximations compactes ; elles ne doivent pas être présentées comme un ANFIS Sugeno complet sans développement supplémentaire.
