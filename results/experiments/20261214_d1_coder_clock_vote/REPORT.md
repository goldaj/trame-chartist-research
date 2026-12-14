# J+1 — choisir un codeur intrahoraire ne choisit pas mieux la direction du jour

Sur 729 dates appariées, **10 247 heures** déclenchent un premier passage entre les deux codeurs et **649 jours** contiennent un vote non neutre. Horloge fixée t−1h et masque quotidien identique. Un codeur "lag 2" reprend le signe avant-dernier, pas un prix futur.

| Choix du codeur avec repli | Score local | Score global | Réparations / dommages |
|---|---:|---:|---:|
| TWIN | 56,473 % | 54,521 % | référence |
| Codeur choisi par la grammaire | 53,305 % | 53,258 % | 162 / 185 |
| Toujours lag 1 | 48,456 % | 51,334 % | 116 / 173 |
| Toujours lag 2 | 56,547 % | 54,546 % | 160 / 160 |

Le simple lag 2 se détache nominalement du codeur adaptatif, mais son écart à TWIN est de **+0,074 point** local, IC descriptif [−4,751 ; +4,710]. Le codeur adaptatif perd 3,168 points localement (IC [−7,485 ; +0,969]). Savoir quel mécanisme encode mieux les signes d'une heure n'établit pas quel avis sera bon demain. Ne pas retoucher les seuils sur ce lot. Ce test n'impose aucune contrainte au volet d'oracle par prévision.

Précontrôles UTC passés, sources épinglées 2020/21 comme dans le [transfert prix](../20261214_d1_flat_trade_state_transfer/REPORT.md). Reproduction : `python d1_coder_clock_vote.py` depuis la racine des sorties gelées (import du registre d'empreintes et du lecteur joint). Aucun fit ni réserve, prix individuels non publiés.
