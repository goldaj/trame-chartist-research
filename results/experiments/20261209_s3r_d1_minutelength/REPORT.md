# D1-729 MINUTELENGTH-D1 · Les minutes un peu plus utiles à J+1, sans gain sur TWIN
 
**1 435 jours entraînables** en remontant à 2013, contre **706** depuis 2015. Même test de 1 826 jours 2017–21 pour tous les bras, poids gelés avant 2017. Le déclencheur d’excursion fonctionne dans **61,12 %** des jours à la minute, contre **51,97 %** à l’heure : **167 frontières supplémentaires**. Elles ajoutent de l’information sur le déroulé, pas 167 cibles journalières indépendantes.
 
| Lecture | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|
| Coupure sur excursion, bougies H1 | 53,148 % | 53,631 % |
| Coupure sur excursion, bougies M1 | 53,835 % | 53,961 % |
| Coupe fixe, bougies H1 | 53,199 % | 53,910 % |
| Coupe fixe, bougies M1 | 54,631 % | 54,521 % |
| TWIN, même cohorte | 54,521 % | 54,521 % |
 
L’événementiel gagne **+0,331 point** en lisant les minutes plutôt que les heures avec le TRAIN long, IC95 % par mois **−0,567 à +1,181**. Ajouter 2013–14 à la variante minute événementielle donne **+0,127 point**, IC95 % **−0,495 à +0,773**. L’interaction résolution × historique est −0,356 point sur ce lot. **Aucun gain établi** face aux autres variantes ni à TWIN ; le +0,110 point brut de la coupe fixe minute entraînée sur la période courte n’est pas promu. Ne pas supposer que la résolution choisie ici maximise la prévision.
 
Données avant 2022 seulement, 2012 peu liquide exclu du pilote. L’or est une autre variante à évaluer sur son support, pas d’injection de PAXG avant 2020. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat individuel republié. Réserve fermée ; aucun ordre.
 
[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/minutelength_d1_729.py) : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/minutelength_d1_729.py minute729/a`.
