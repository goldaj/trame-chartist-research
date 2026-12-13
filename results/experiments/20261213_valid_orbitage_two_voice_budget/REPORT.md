# VALID · ORBITAGE : ce qui manque réellement à l’arbitre

Sur 1 826 jours, les modèles court et long se contredisent **259 fois**. Un arbitre qui connaît les réponses pourrait monter à **61,241 %**, mais le routage existant n'en utilise effectivement que quatre : deux corrections et deux dégradations. Il atteint **55,402 %**, contre **55,394 %** avec le court seul. Ajouter l’option TWIN ne donne **62,919 %** qu’à l’arbitre omniscient, et ne fournit aucun signal causal pour choisir.

| Remplacer le court par le long sur toutes leurs divergences | Non-hausses | Hausses |
|---|---:|---:|
| Erreurs du court réparées | 90 | 10 |
| Bonnes décisions du court dégradées | 13 | 146 |

Le modèle long ne manque pas de votes distincts (100 réparations possibles), mais émet plus de mauvais votes (159). Il faudrait capter **environ 79 % du gain pondéré maximal** en supposant zéro nouvelle erreur pour atteindre 60 %. Les 90 réparations de non-hausses et les 146 dégâts sur hausses correspondent au même sens observable de bascule (court hausse → long non-hausse) : connaître seulement le sens de leur désaccord ne permet donc pas de les séparer. L’autre sens ne répare que 10 cas et en abîme 13. Tester un jour un filtre nouveau sur variables connues à l’origine et témoins à budget égal, sans réoptimiser sur ces dates. Aucune promotion de modèle.

TWIN 54,521 %, long seul 53,043 %, garde moyenne 54,697 %. Deux replays identiques sur fichiers d’origine empreintés et grille UTC vérifiée. Aucune donnée individuelle publiée, pas de fit, réserve 2022–26 fermée. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json). `OPENBLAS_NUM_THREADS=1 python replay.py <archive_ORBITAGE> <archive_TWIN>`.
