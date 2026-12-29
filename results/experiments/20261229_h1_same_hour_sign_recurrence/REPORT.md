# Récurrence des signes à la même heure UTC — BTC H+1

[Protocole](PROTOCOL.md) gelé au commit e65bd87d874fbd6f0951c84c78f1debb1dfa188f. 20 évaluations, deux replays byte-identiques ; 16 SHA, 16 fixtures, 367 préfixes ; 4 243 TRAIN et 4 416 heures inutilisées. DEV 2019 août–septembre, novembre–décembre, 1 363 chacun. Même fenêtre et cible pour tous les bras ; trous respectés. Le warmup commun i≥100 retire 80 origines par segment par rapport à i≥20, donc scores non directement comparables aux anciens lots.

| Bras | Août–septembre BA % | Borne vs LAST (pp) | Novembre–décembre BA % | Borne vs LAST (pp) |
|---|---:|---:|---:|---:|
| LAST | 54,996 | 0,000 | 56,800 | 0,000 |
| COUNT8 | 55,374 | 0,147 | 56,653 | -0,369 |
| CONTIG4 | 54,996 | 0,000 | 56,800 | 0,000 |
| PERIOD23 | 54,996 | 0,000 | 56,800 | 0,000 |
| PERIOD24 | 54,996 | 0,000 | 56,800 | 0,000 |
| PERIOD25 | 54,996 | 0,000 | 56,800 | 0,000 |
| RECENT24 | 55,098 | -0,452 | 56,626 | -0,971 |
| OLD24 | 54,996 | 0,000 | 56,800 | 0,000 |
| WORD24 | 55,633 | -0,275 | 56,315 | -1,748 |
| WORD24-REV | 55,633 | -0,275 | 56,315 | -1,748 |

PERIOD24 est un contexte réellement distinct du compte des quatre heures contiguës sur 983/943 cas et de PERIOD23/25 sur 1028/1016 puis 989/984. Mais les cinq bras CONTIG4/PERIOD23/24/25/OLD24 reproduisent exactement LAST, zéro bascule. WORD24 et WORD24-REV sont également des relabels exacts. WORD24 ajoute 42 réparations et 37 dégradations au premier test (55,633 %, borne −0,275 pp vs LAST, −0,662 vs COUNT8), puis 41 réparations et 49 dégradations (56,315 %, borne −1,748 vs LAST, −1,643 vs COUNT8). RECENT24 : 15/15 puis 19/22. Ni les quatre jours précédents ni un encodage ordonné ne produisent une amélioration transportée. 
Pas de comparaison directe à CUT, dont les vecteurs exacts ne sont pas joints ; pas de validation confirmatoire, réserve fermée. Commande : `python run.py <archives-2018S1> <archives-2018T3> <archives-2018T4> <archives-2019>` ; 16 SHA dans code, résultats agrégés uniquement.
