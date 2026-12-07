# H1-272 — COTMARGIN : le premier test des positions CFTC ne bat pas CUT

Les positions nettes des leveraged money du CME ont été normalisées par l'intérêt ouvert, puis ajoutées au modèle CUT sous forme de niveau, variation et interactions. Les heures de disponibilité suivent une convention de +1 jour après le pied éditorial, avec un bras +2 jours. Chaque bras utilise la même intersection ; hors intersection, CUT est reproduit exactement.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT gelé | 55,7143 % | 0,2456420 | 0 |
| Positions +1 jour | 55,6808 % | 0,2456415 | 151 |
| Âges seuls | 55,6939 % | 0,2456389 | 131 |
| Positions décalées d'un rapport | 55,6770 % | 0,2456402 | 139 |
| Positions +2 jours | 55,6863 % | 0,2456453 | 131 |

43 800 origines, 28 321 admissibles, 27 534 ajustées (42 mois, seulement 167 rapports distincts pour le bras principal). −0,0335 point vs CUT ; IC95 % apparié [−0,0812 ; +0,0167] point. 12/42 mois au-dessus de CUT. Sur les seules origines ajustables : 56,0567 % contre 56,1073 % pour CUT. Le témoin âge fait au moins aussi bien sur les deux métriques ; le retard supplémentaire ne sauve pas le résultat. Cette forme du signal n'apporte pas de gain horaire établi, et ne suffit pas à juger D1.

Politique temporelle : date du pied +1/+2 jours locaux à minuit New York, jamais minute réelle affirmée. Rapports manquants exclus, sans interpolation ni propagation au-delà des conditions de continuité et d'âge. [Qualification amont](../20261207_s3r_d1_footclock21b/REPORT.md). Fixtures : changement d'heure, publication en retard, calendrier, invariance du passé et labels d'évaluation. Rejeu exact des métriques et prédictions locales, sans publication des séries. Aucun accès aux réserves ni ordre.

Protocole `3c59d1d29664de0a1a81ca17b1b0d6704be6a532`. Code `research/s3r_exotic/cotmargin_h1_272.py` ; `python -m research.s3r_exotic.cotmargin_h1_272 --out exotic272`. Dépendances et hashes dans les [métriques](metrics.json).
