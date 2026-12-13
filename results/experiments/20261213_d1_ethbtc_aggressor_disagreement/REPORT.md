# J+1 · Désaccord entre achats agresseurs ETHBTC et prix

Sur **358 jours appariés en 2021**, le motif est détecté sur **67 jours**, après 61 apparitions en TRAIN (353 jours). Le décodeur ajusté **ne change aucune décision**, donc **55,941 %** est la direction déjà émise par TWIN sur cette cohorte, pas un gain. Le Brier calculé sur le score relatif au seuil est légèrement plus mauvais (+0,000075). Même résultat de direction pour le flux non filtré et pour le flux retardé sur le même masque.

| Bras sur mêmes dates | Précision équilibrée |
|---|---:|
| TWIN | 55,941 % |
| Absorption pondérée | 55,941 % |
| Même signe et masque sans poids d'amplitude | 54,279 % |
| Signe du prix seul | 53,595 % |

Le témoin sans amplitude émet 34 changements, 14 utiles et 20 néfastes. Le fait de le battre ne démontre pas de pouvoir prédictif : ici, cela revient à ne pas modifier la direction. Le prix seul dégrade la précision équilibrée malgré une amélioration du Brier relatif au seuil. Pas de nouveau seuil testé après coup et pas de résultat à 60 %.

Agrégation six heures par volume base, origine clôture cible −24 h, dernière heure conservatrice non utilisée. Les sept lignes incomplètes restent écartées comme à [H+1](../20261213_h1_ethbtc_aggressor_disagreement/REPORT.md). Précontrôle UTC sur trois cas, double rejeu identique, aucune réserve. `OPENBLAS_NUM_THREADS=1 python run.py dossier_archives_ETHBTC archive_twin.npz` (NumPy). [Protocole](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json).