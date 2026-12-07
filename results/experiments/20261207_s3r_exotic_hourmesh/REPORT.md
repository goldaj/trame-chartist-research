# H1-283 — HOURMESH : le couplage prix–volume ne gagne pas non plus à H+1

La grammaire de [MESH D1](../20261207_s3r_d1_mesh/REPORT.md) est appliquée sans nouveau réglage à une fenêtre horaire glissante de 24 heures. Les témoins font la somme (au lieu de la différence) des deux interactions, ou décalent les volumes seuls.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT gelé | 55,7143 % | 0,245642 | — |
| HOURMESH | 55,6801 % | 0,245639 | 91 |
| Symétrique | 55,6844 % | 0,245601 | 375 |
| Volumes tournés | 55,6889 % | 0,245643 | 45 |

Écart −0,034 point vs CUT, IC95 % [−0,073 ; +0,004] ; 16/59 mois devant CUT. Le témoin symétrique améliore un peu plus le Brier. L'hypothèse spécifique de l'ordre volume–prix ne bat aucun repère, sur cette cible horaire comme sur la cible quotidienne. Les horizons ne constituent pas deux validations indépendantes.

43 800 origines 2017–21 ; fixture alignée reproduit bit à bit les trois encodages quotidiens, tests du futur, échelle, trou et labels, double exécution exacte. Protocole `3b0ab3f3077b8a69267e0a42620ec04d589637ad`. Code `research/s3r_exotic/hourmesh_h1_283.py` ; `python -m research.s3r_exotic.hourmesh_h1_283 --out exotic283`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
