# VALID — Quinze variantes d’apprentissage examinées, aucune à promouvoir
Réconciliation des agrégats, sans nouveau fit. Trois familles : pondérer les retours déjà clos, compter les désaccords plutôt que le calendrier, choisir quotidiennement l’expert selon sa perte. **1 variante sur 15** fait monter la précision directionnelle équilibrée dans les deux lots 2020/21 ; **0 sur 15** fait également baisser le Brier les deux années. Ce sont des variantes corrélées sur les mêmes périodes, pas quinze validations indépendantes.

| Variante illustrative | Δ précision équilibrée 2020 / 2021 | Directions justes nettes 2020 / 2021 |
|---|---:|---:|
| J+1, réapprentissage à poids égaux | +1,627 / −4,962 pts | 0 / −18 |
| J+1, sept désaccords résolus | +2,172 / −2,007 pts | +7 / −7 |
| J+1, routeur selon Brier | +1,481 / −0,081 pt | +3 / 0 |
| H+1, sept désaccords résolus | +0,104 / +0,082 pt | +10 / +7 |

La dernière ligne est la seule hausse directionnelle répétée, mais la perte probabiliste H+1 baisse de 0,000060 en 2020 et augmente de 0,000067 en 2021. Elle ne franchit pas le filtre exploratoire fixé ici ; ce filtre ne constitue pas un test de significativité. **Conserver la mécanique prédire → noter → apprendre**, ne pas promouvoir ces variantes. Réallouer l’effort produit vers l’information nouvelle (et non une nouvelle combinaison de poids sur les mêmes lots) ou une réplication sur une période exploratoire réellement différente. Toute confirmation des 60 % reste indépendante et préspécifiée.

[Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](metrics.json) · [Pondération H+1](../20261215_h1_prequential_outcome_amplitude_weights/REPORT.md) · [Pondération J+1](../20261215_d1_prequential_outcome_amplitude_weights/REPORT.md) · [Routeurs J+1](../20261216_d1_class_balanced_fresh_router/REPORT.md) · [Désaccords horaires](../20261216_valid_h1_decisive_feedback_clock/REPORT.md) · [Désaccords quotidiens](../20261216_valid_d1_decisive_feedback_clock/REPORT.md). Réserve fermée.
