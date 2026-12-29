# Pondération par classe : le BTC ne change pas, LTC gagne sans transport robuste

[Protocole avant score](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 SHA, 257 fixtures et 184 préfixes, deux replays identiques octet pour octet. 72 scores (40 replays de bras bruts/repères, 32 bras pondérés) et huit replays des oracles. Comparaison exacte principale (EXACT-WEIGHTED vs EXACT-RAW).

| Actif / fenêtre | Poids TRAIN non-hausse / hausse | LAST | PEER | ALL brut | LAST brut | EXACT brut | ALL pond. | LAST pond. | EXACT pond. | Lag pond. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 74/74 | 51,005 | 52,368 | 49,974 | 50,108 | 51,521 | 49,974 | 50,108 | 51,521 | 49,011 |
| BTC 2020–2021 | 74/74 | 57,362 | 56,740 | 57,086 | 56,528 | 58,094 | 57,086 | 56,528 | 58,094 | 55,928 |
| ETH 2019 | 73/75 | 56,510 | 52,593 | 55,031 | 55,178 | 54,404 | 55,031 | 55,178 | 54,404 | 55,599 |
| ETH 2020–2021 | 73/75 | 55,271 | 57,646 | 55,271 | 56,611 | 56,141 | 55,271 | 56,736 | 56,266 | 55,271 |
| XRP 2019 | 69/79 | 58,100 | 56,267 | 56,267 | 56,923 | 54,367 | 56,131 | 54,962 | 54,563 | 56,855 |
| XRP 2020–2021 | 69/79 | 56,684 | 55,998 | 56,465 | 56,495 | 56,908 | 56,684 | 57,110 | 57,150 | 54,634 |
| LTC 2019 | 69/79 | 53,709 | 54,332 | 54,332 | 54,294 | 52,740 | 54,332 | 54,294 | 54,129 | 49,865 |
| LTC 2020–2021 | 69/79 | 53,245 | 51,973 | 51,973 | 52,285 | 53,075 | 52,359 | 53,677 | 54,019 | 54,641 |

**BTC :** TRAIN compte exactement 74 cas de chaque classe ; les poids sont égaux, donc aucun changement des décisions EXACT entre brut et pondéré dans les deux fenêtres. 58,094 % récent est un rejeu du résultat précédent, pas un nouveau gain. La borne face à LAST reste −1,040 pp.

**ETH :** une réparation additionnelle, aucune dégradation pour EXACT récent (+0,124 pp face au brut, borne 0) ; 56,266 % vs LAST 55,271 %, encore sous PEER 57,646 %. LAST pondéré 56,736 %, sous PEER aussi. Pas de transport 2019.

**XRP :** EXACT pondéré récent 57,150 vs56,908, 22R18D face au brut, borne −1,020 pp ; 2019 encore sous LAST. **LTC :** 2019 EXACT pondéré +1,389 pp face au brut (5R0D, borne +0,532), mais 54,129 % sous PEER 54,332 %. Récent 54,019 vs53,075, 14R6D, borne −0,208 ; sous lag pondéré54,641. Les témoins bruts et pondérés ne changent pas le score sur le même support de la même façon ; le lag a des désaccords distincts.

Décision : aucune promotion. Les poids TRAIN corrigent la définition de la récompense du routeur, pas le manque d'information prédictive. L'équilibre parfait de BTC empêche un test non trivial de cette hypothèse sur ce petit historique TRAIN ; ne pas choisir une autre période pour fabriquer un effet. Une future comparaison peut évaluer des poids de classe estimés sur préfixe causal contre ces poids gelés, sans utiliser les proportions de TEST. Réserve fermée ; pas de données par origine.
