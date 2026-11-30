# Rapport de validation technique — version remise

Date de vérification : 30 novembre 2026.

## Résultats réellement obtenus

| Notebook | Vérification | Résultat |
|---|---|---|
| 01 — Exploration | Exécution complète sur le dataset fourni (4 470 fichiers) | **Réussie** |
| 02 — Prétraitement | Exécution complète sur le dataset fourni | **Réussie** |
| 03 — Extraction | Exécution de contrôle sur un sous-échantillon de 10 images par classe | **Réussie** ; l'exécution complète a dépassé la fenêtre de temps disponible |
| 04 — Machine Learning | Analyse statique et correction de l'encodage des classes pour XGBoost ; essai complet de validation croisée interrompu par la limite de temps | **Non certifiée de bout en bout** |
| 05 — Deep Learning M1–M5 | Syntaxe vérifiée ; TensorFlow absent de l'environnement de contrôle | **Non exécuté** |
| 06 — Deep Learning M6–M8 | Syntaxe vérifiée ; TensorFlow absent de l'environnement de contrôle | **Non exécuté** |
| 07 — Ablation | Syntaxe vérifiée ; correction de A3 pour utiliser réellement la fusion RGB+HSV+LAB ; TensorFlow absent | **Non exécuté** |
| 08 — Évaluation et application | Syntaxe vérifiée ; correction pour ne pas traiter les modèles siamois à deux entrées comme des classifieurs softmax mono-image ; TensorFlow absent | **Non exécuté** |

## Contrôles transversaux

- Les cellules Python des huit notebooks passent l'analyse syntaxique (`ast.parse`).
- Les notebooks 01 et 02 ont été exécutés sans erreur sur le jeu de données complet dans l'environnement disponible.
- Le notebook 03 a été exécuté avec succès sur un échantillon réduit (10 images par classe), ce qui valide le chemin de calcul des descripteurs, mais pas le temps d'exécution complet sur 4 470 images.
- Le défaut XGBoost rencontré pendant l'essai du notebook 04 a été identifié : XGBoost exige des étiquettes entières contiguës. Le notebook encode maintenant les étiquettes pour l'entraînement XGBoost puis les reconvertit avant le calcul des métriques. L'adaptateur a été testé indépendamment avec succès.
- Les notebooks 05 à 08 n'ont pas été exécutés, car TensorFlow n'est pas installé dans l'environnement de contrôle. L'environnement de contrôle utilise Python 3.13 alors que le README recommande Python 3.10 ou 3.11 pour la compatibilité TensorFlow.

## Limites qui restent à lever avant de considérer la validation comme complète

1. Exécuter intégralement le notebook 03 sur les 4 470 images et mesurer le temps/mémoire.
2. Exécuter le notebook 04 sur l'ensemble des caractéristiques et terminer la validation croisée.
3. Installer les dépendances dans un environnement Python 3.10/3.11 avec TensorFlow compatible, puis exécuter les notebooks 05, 06 et 07.
4. Exécuter le notebook 08 après génération des résultats, modèles et métriques précédents.
5. Vérifier sur le modèle réellement retenu le comportement de l'application Streamlit avec une image externe.

## Transparence scientifique

Aucun score de classification n'est annoncé comme résultat obtenu dans ce rapport. Les essais sur sous-échantillon sont uniquement des tests techniques de chemin d'exécution et ne constituent pas des résultats expérimentaux du projet. Les architectures neuro-floues implémentées sont décrites dans les notebooks comme des approximations compactes ; elles ne doivent pas être présentées comme un ANFIS Sugeno complet sans développement supplémentaire.
