# H+1 · Plafond des corrections confinées aux heures peu actives

**Sur 43 800 heures de 2017–21, corriger parfaitement toutes les erreurs des heures à 50 minutes actives ou moins ne donnerait que 58,680 %.** Il resterait au moins **562 corrections parfaites supplémentaires** à faire dans les heures à 51–60 minutes actives, en supposant qu'elles viennent toutes de la classe donnant le plus de poids à chaque correction. C’est une borne, pas un score ni une stratégie exécutable.

| Règle autorisant les corrections | 2014–16 OOF (25 391 h) | 2017–21 (43 800 h) |
|---|---:|---:|
| Aucune, CUT | 57,580 % | 55,714 % |
| ≤30 minutes actives | 64,095 % | 55,896 % |
| ≤50 minutes actives | 87,297 % | 58,680 % |
| Toutes les heures | 100 % | 100 % |

Sur l’historique récent, ≤30 offre 80 erreurs et ≤50 en offre 1 301 ; dans le premier cas même un oracle laisse **1 748** autres corrections parfaites nécessaires. Les bons plafonds anciens viennent en partie de la couverture, sans preuve qu’une règle aurait su choisir les corrections. Pour avancer, viser les heures actives ou un signal complémentaire qui couvre aussi ces heures ; ne pas réoptimiser un seuil sur les petits lots anciens en espérant changer ce constat. Les autres familles de signaux ne sont pas bornées par cet exercice.

Même agrégat pré-2022 que [le transfert d’activité](../20261213_h1_active_minute_period_transfer/REPORT.md), deux replays identiques et contraintes d’exhaustivité vérifiées par fractions exactes. Pas de nouveau fit ni d’accès aux réserves. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json). `python replay.py <agrégat-rejoué-du-transfert>`.
