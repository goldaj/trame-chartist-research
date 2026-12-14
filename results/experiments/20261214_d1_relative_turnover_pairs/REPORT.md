# J+1 — Le moment des gros volumes ne bat pas le témoin

Entraînement 364 origines 2016, puis 363 jours UTC communs en 2021. Étiquettes concordantes avec TWIN, test des trois fixtures de clôture UTC passé. Candidat volontairement frugal, sans ajout à TWIN.

| Bras | Précision équilibrée |
|---|---:|
| TWIN local | **55,711 %** |
| Vote du gros volume signé tôt/tard | 49,122 % |
| Même vote sans tôt/tard | 50,410 % |
| Vote du plus grand mouvement tôt/tard | 46,628 % |
| Volume et paires permutées | 49,654 % |

Candidat : 72 corrections / 95 dommages vs TWIN ; différence −6,588 points, intervalle descriptif de semaines [−13,052 ; +0,034] points. Le sens temporel des paires est derrière son propre témoin ; aucun signal sélectif établi, pas de promotion. Ceci n’exclut pas un ordre pertinent sous une autre segmentation. Aucune réserve ni données individuelles publiées.

Protocole `42245ee97dd34f328a7a48bbef8715924df7d760`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py BITSTAMP_2016.gz BITSTAMP_2021.gz TWIN_GELÉ.npz` (NumPy et scikit-learn).
