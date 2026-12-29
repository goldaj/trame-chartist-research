# Routeur de réparation des pairs : BTC atteint 58,094 % descriptifs, sans preuve de gain

[Protocole avant score](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 SHA, 256 fixtures de mutation des futurs labels, 184 préfixes, deux replays identiques octet pour octet. 56 scores et huit oracles ; modèles gelés en TRAIN et routeurs alimentés seulement une fois leur cible réalisée (sauf OFFLINE). Pas de données individuelles.

| Actif / fenêtre | Désaccords | LAST | PEER | ALL | LAST-CONTEXT | EXACT | LAG | OFFLINE | Oracle union |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 91 | 51,005 | 52,368 | 49,974 | 50,108 | 51,521 | 49,011 | 51,005 | 64,151 |
| BTC 2020–2021 | 175 | 57,362 | 56,740 | 57,086 | 56,528 | 58,094 | 55,928 | 57,362 | 69,049 |
| ETH 2019 | 76 | 56,510 | 52,593 | 55,031 | 55,178 | 54,404 | 55,599 | 56,510 | 64,995 |
| ETH 2020–2021 | 138 | 55,271 | 57,646 | 55,271 | 56,611 | 56,141 | 55,271 | 55,271 | 65,813 |
| XRP 2019 | 86 | 58,100 | 56,267 | 56,267 | 56,923 | 54,367 | 57,805 | 58,100 | 68,982 |
| XRP 2020–2021 | 153 | 56,684 | 55,998 | 56,465 | 56,495 | 56,908 | 56,684 | 56,684 | 66,758 |
| LTC 2019 | 79 | 53,709 | 54,332 | 54,332 | 54,294 | 52,740 | 51,959 | 54,317 | 64,835 |
| LTC 2020–2021 | 142 | 53,245 | 51,973 | 51,973 | 52,285 | 53,075 | 53,783 | 50,509 | 62,253 |

**BTC récent.** EXACT 58,094 % vs LAST 57,362 %, +0,732 pp (35 réparations, 28 dégradations, borne basse −1,040 pp). Il dépasse descriptivement PEER, ALL et LAG, mais les bornes comparatives sont respectivement −1,186, −0,606 et −0,346 pp. En 2019, 51,521 vs 51,005 %, 13R11D, borne −1,689 ; sous PEER 52,368 %. Les deux fenêtres partagent le modèle initial et le routeur évolue à partir des réponses déjà connues. EXACT-OFFLINE ne bascule pas pour BTC, donc la mise à jour permet des décisions nouvelles, mais ne prouve pas une amélioration robuste. 

**ETH récent.** LAST-CONTEXT 56,611 % contre LAST 55,271 %, 12R1D, borne +0,519 pp ; EXACT 56,141 %, 13R6D, borne +0,107 pp. Les deux restent sous PEER 57,646 % ; 2019 les deux perdent face à LAST. Le signal de pairs déjà constaté n'est donc pas une confirmation indépendante. XRP et LTC n'offrent pas de transport robuste.

**Interprétation.** Le classement local de corrections peut améliorer un peu le score ponctuel BTC, pas démontrer l'objectif. Oracle union BTC 69,049 % sur 2020–21 seulement, non prévisionnel. Le seuil 50 % est ici en fréquence brute et non en masse équilibrée ; un futur contrôle à pondération fixée avant TEST peut mesurer cette distinction sans sélectionner un seuil sur ces scores. LAG a un masque distinct, non placebo apparié. Les quatre actifs viennent de la même plateforme et les fenêtres ne sont pas indépendantes. Pas de promotion, réserve fermée.
