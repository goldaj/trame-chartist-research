# D1-731 SEAMCONFIRM · Attendre la confirmation d’une rupture
 
Sur les **1 826 jours**, deux résolutions confirment la même rupture dans **1 026 fenêtres (56,19 %)** : il faut désigner la même heure de rupture deux fois de suite, en examinant seulement les préfixes déjà clos. Le fragment se ferme en moyenne **5,25 heures après** la rupture qu’il désigne. L’horodatage du token reste celui de la confirmation, jamais celui de la rupture ancienne. Témoin minute retardé : 612 confirmations ; stabilité H1 seule : 1 826.
 
| Lecture | TRAIN 2015–16 (705 jours) | TRAIN 2013–16 (1 433 jours) |
|---|---:|---:|
| Confirmation H1 et M1 | 53,962 % | 54,056 % |
| Confirmation H1 seule | 52,292 % | 52,851 % |
| Témoin minute décalé | 53,910 % | 54,029 % |
| Coupe fixe | 53,080 % | 53,716 % |
| TWIN | 54,521 % | 54,521 % |
 
La confirmation multi-échelle gagne **+1,205 point** en brut face à H1 seul avec TRAIN long (IC95 % par mois **−0,426 à +2,905**). Elle est seulement **+0,027 point** devant la minute désynchronisée et reste sous TWIN. Détecter plus strictement une rupture change la syntaxe, sans établir de signal directionnel. La règle se distingue d’un découpage optimal calculé à la fin : la confirmation basée sur deux préfixes successifs est engagée pendant la lecture du passé.
 
Même cible BTC/USD. La variante en or sera à comparer sur une source minute post-listing qualifiée ; aucun PAXG précoce ou historique reconstitué. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat individuel republié. Réserve fermée ; aucun ordre.
 
[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/seamconfirm_d1_731.py) : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/seamconfirm_d1_731.py seam731/a`.
