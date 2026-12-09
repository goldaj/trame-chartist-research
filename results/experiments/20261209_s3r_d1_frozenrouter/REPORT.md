# D1-802 · FROZENROUTER

**Le choix selon la situation ne bat pas le choix fixe.** Deux têtes apprennent en 2013–14 (592 et 150 fermetures) puis prédisent sans réapprentissage en 2015–16, seule période utilisée pour apprendre le routeur. Le routeur regarde laquelle des grammaires a fermé au moins une heure avant l’autre. En 2017–21 les deux ferment ensemble 678 jours ; si une seule ferme, les quatre routeurs reprennent tous la même correction. Quand aucune ne ferme, ils reprennent TWIN.

| Route | Tous les jours (1 826) | Deux fermetures (678) |
|---|---:|---:|
| Horaire de fermeture de la veille | 53,063 % | 54,217 % |
| Moyenne systématique 50/50 | 53,097 % | 54,292 % |
| Route par situation actuelle | 53,350 % | 55,053 % |
| Meilleur choix global en calibration | 53,452 % | 55,321 % |
| TWIN gelé | 54,521 % | 56,646 % |

Le routeur dynamique choisit FORBIDDENPHRASE quand les fermetures sont proches ou quand cette grammaire ferme plus tôt (81 et 55 exemples de calibration). Dans la situation inverse, seuls 38 jours existent et la moyenne reste en place au lieu de choisir PARIKHRETURN avec trop peu d’exemples. Il ne faut donc pas interpréter ce pilote comme une alternance réussie entre deux experts : c’est essentiellement un choix fixe assorti d’un scénario de repli.

Le delta contre moyenne est +0,254 point (IC mois 95 % [−0,377 ; +0,967], 22 réparations et 19 dégradations). Contre TWIN, −1,170 point [−2,525 ; +0,252], 71 réparations contre 95 dégradations. Brier dynamique 0,247990 contre 0,247736. La calibration s’appuie sur le taux TRAIN plus correction, pas sur un TWIN non vérifié en 2015–16 ; ce décalage entre calibration et déploiement du modèle peut limiter le test. Aucune sélection à partir des réponses 2017–21 ; aucune nouvelle grammaire.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/frozenrouter_d1_802.py) · [Métriques et empreintes](metrics.json). Fixtures des trois états et d’un échantillon inadmissible ; répliques agrégées et privées identiques à l’octet. Réserve 2022–26 fermée. Commande depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/frozenrouter_d1_802.py /tmp/trame-frozenrouter
```
