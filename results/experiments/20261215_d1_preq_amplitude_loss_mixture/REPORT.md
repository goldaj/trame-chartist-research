# J+1 — Pondérer par les erreurs récentes n’améliore pas le mélange à poids égaux

La boucle choisit le poids de la grammaire à partir des 60 derniers jours d’erreurs déjà connues. Comparaison au mélange égal et au compteur simple, deux grammaires, 730 puis 731 jours BTC. La direction reste exactement celle de TWIN. Les écarts suivants sont des gains de log-loss d’amplitude, positifs si le mélange adaptatif fait mieux.

| Période | Grammaire | Gain vs mélange égal [IC95 %] | Gain vs compteur 90 j [IC95 %] | Poids médian de la grammaire |
|---|---|---:|---:|---:|
| 2018–19 | Intervalles | -0,00095 [-0,01047 ; 0,00854] | 0,01672 [-0,00131 ; 0,03962] | 56,8 % |
| 2018–19 | Volume signé | 0,00224 [-0,00516 ; 0,01036] | 0,02858 [0,00805 ; 0,05174] | 72,4 % |
| 2020–21 | Intervalles | -0,00598 [-0,01418 ; 0,00195] | -0,00058 [-0,01384 ; 0,01508] | 31,6 % |
| 2020–21 | Volume signé | -0,00669 [-0,01295 ; -0,00018] | -0,00090 [-0,01208 ; 0,01205] | 35,1 % |

**Pas d’avantage établi sur le mélange égal.** Le seul avantage clair sur le compteur seul, avec Volume signé en 2018–19, ne se reproduit pas en 2020–21 ; sur cette deuxième période, la pondération pénalise même la log-loss par rapport au mélange égal. Tous les intervalles en token exact comprennent zéro, contre chacun des deux témoins. C’est un test de l’utilité de suivre les erreurs récentes, pas une preuve que toute pondération est inutile.

La pondération est étendue : le poids médian d’Intervalles passe d’environ 57 % à 32 % d’une période à l’autre, et l’ensemble des poids balaie une grande partie de [0 ; 1]. Cette réactivité n’a pas suffi. Garder les références simples ; ne pas essayer de rattraper le résultat en choisissant une nouvelle durée sur ces dates. Aucun accès à la réserve ni usage financier.

[Protocole avant fit](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Depuis la racine du panel : `python check.py BASE.py NATIVE.py`.
