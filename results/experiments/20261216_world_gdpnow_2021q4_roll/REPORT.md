# WORLD — GDPNow : un faux choc de 6,41 points si l’on oublie le trimestre
Autour de l'[estimation avancée du PIB T3 par le BEA](https://www.bea.gov/news/2021/gross-domestic-product-3rd-quarter-2021-advance-estimate) le 28 octobre 2021 à 08h30 EDT, l'[index ALFRED GDPNow](https://alfred.stlouisfed.org/release?rid=386) identifie les éditions voisines. Quatre des six pages choisies ont été vérifiées (les 4 et 10 novembre étaient sans réponse HTTP).

| Paire d’éditions | Trimestre(s) | Différence arithmétique | Interprétation |
|---|---|---:|---|
| 19→27 oct. | T3 → T3 | −0,3378 point | Révision du même trimestre |
| 27→29 oct. | T3 → T4 | +6,4096 points | **Changement de cible, pas une révision** |
| 29 oct.→1er nov. | T4 → T4 | +1,5591 point | Révision du même trimestre |

L'heure publiée du BEA n'atteste pas l'heure de diffusion de GDPNow, un autre produit. Le token macro doit porter l'identifiant de trimestre et réinitialiser son comparateur à la première estimation d'un autre trimestre (la variation n'est alors pas définie). Pas d'interpolation à travers les deux éditions non récupérées, ni jointure BTC, score ou observation de réserve lue.

[Protocole avant récupération](PROTOCOL.md) · [Code](check.py) · [Éditions et empreintes](results.json).
