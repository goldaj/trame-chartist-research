# Transfert H+1 de la porte de preuve par blocs de feedback

Préenregistré avant fit. Deux replays identiques, 16 SHA, 125 fixtures de signes de blocs, 364 préfixes des features. 4 215 TRAIN (615/672/744/720/744/720), 4 416 inutilisées pour fit, 1 335 + 1 335 DEV historiques. Garde 128h identique sur tous les bras pour disposer du placebo de 30h ; ne pas comparer sans appariement aux lots à 100h. Décodeurs mensuels figés, COUNT8 joint du dernier signe et compte. GATE-3 exige avantage strict sur trois blocs de 30h et sur le total des 90 réponses strictement précédentes ; GATE-2/1 ablations. Anti et récent sont sur le même masque que GATE-3.

| Bras | Août–septembre BA % | Novembre–décembre BA % | Bornes basses vs LAST (pp) |
|---|---:|---:|---:|
| LAST-FULL | 54.954 | 57.019 | 0.000 / 0.000 |
| COUNT-FULL | 55.268 | 57.022 | 0.078 / -0.149 |
| BEST90 | 55.101 | 56.457 | -1.366 / -2.163 |
| WORST90 | 51.462 | 56.521 | -5.571 / -2.212 |
| GATE-3 | 56.176 | 56.730 | 0.302 / -0.938 |
| GATE-2 | 54.701 | 56.950 | -1.646 / -1.449 |
| GATE-1 | 54.958 | 56.534 | -1.491 / -2.072 |
| GATE-3-LAG30 | 55.425 | 57.274 | -0.443 / -0.499 |
| GATE-3-ANTI | 51.516 | 54.756 | -5.661 / -4.368 |
| GATE-3-RECENT | 54.761 | 57.159 | -0.486 / -0.048 |

**Premier intervalle :** GATE-3 56,176 % vs LAST 54,954 % (34 réparations/19 dommages, borne +0,302 pp), vs anti et récent bornes +2,293 et +0,499 pp ; activation 343/1 335 et 53 changements effectifs. Contre COUNT-FULL 55,268 %, borne −0,027 pp, contre BEST −0,269 et délai −0,116 : le résultat ne franchit pas tous les témoins préfixés. Dans le second intervalle, 238 activations et 48 changements, 22R26D ; 56,730 % vs LAST 57,019 %, borne −0,938 pp. Le témoin retardé y est même meilleur descriptivement (57,274 %). Le filtre peut limiter les erreurs d'un routeur peu stable ; il ne valide pas un gain transporté. COUNT-FULL et LAST proches (respectivement quatre et deux changements) sur les deux fenêtres. Aucun nouveau 60 % confirmé, réserve fermée, pas de promotion ni recherche de durée a posteriori.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json)
