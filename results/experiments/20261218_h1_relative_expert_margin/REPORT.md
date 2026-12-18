# TRAME : choisir un expert par sa marge relative

**Aucun seuil ne passe la sélection TRAIN.** Quand un expert en désaccord est plus affirmatif que CUT, rapporter sa marge à sa médiane historique ne permet pas de trouver une règle qui aide dans chacune des trois années de sélection.

| Variante | Meilleur gain dans l'année la moins favorable, TRAIN | Basculements MONITOR | Score MONITOR |
|---|---:|---:|---:|
| Marges normalisées | −0,47 pt | 0 | 55,31 % |
| Marges brutes | −0,42 pt | 0 | 55,31 % |
| Magnitudes normalisées, retardées d'une heure | −0,78 pt | 0 | 55,31 % |

Les trois scores MONITOR sont **le même CUT** (17 520 heures en 2020–2021) : le mécanisme de repli s'applique, ce ne sont pas trois modèles qui auraient obtenu ce score. Le test porte sur des marges de prédictions déjà gelées, pas sur un nouvel entraînement ou leur calibration probabiliste indépendante. Il ne justifie pas de relâcher le critère après coup, ni de conclure sur d'autres métriques de confiance. La réserve 2022–2026 reste fermée.

Reproduction : `python run.py /chemin/vers/exotic115/private_predictions.npz` (Python 3 + NumPy ; empreinte vérifiée dans le code). Seules les agrégations sont publiées.

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json).
