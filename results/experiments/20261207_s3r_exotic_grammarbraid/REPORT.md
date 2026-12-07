# H1-422 GRAMMARBRAID — deux lectures parallèles s'enchevêtrent, sans mieux prédire

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/grammarbraid_h1.py) · [Agrégats](metrics.json)

Les deux grammaires (rupture et répétition) lisent H1 indépendamment, puis échangent quatre descripteurs sur les derniers fragments clos : recouvrement, opposition, efficacité et âge. Ce n'est pas un vote entre décisions ni une bascule de grammaire. Les derniers signes s'opposent sur **16 876 des 43 056** origines ajustées. Recouvrement moyen : 31,92 % réel contre 44,80 % du témoin retardé dont les marges contemporaines sont inchangées ; le témoin conserve les données marginales mais pas la distribution des recouvrements.

| Bras sur 43 800 origines | Précision directionnelle équilibrée |
|---|---:|
| CUT | 55,714 % |
| Rupture seule | 55,735 % brut, non confirmé |
| Répétition seule | 55,623 % |
| Concaténation des deux | 55,612 % |
| Enchevêtrement réel | 55,589 % |
| Liaisons avec décalage d'une semaine | 55,577 % |

Enchevêtrement moins concaténation : −0,023 point (IC95 mensuel [−0,097 ; +0,049]). Face à CUT : −0,126 point (IC [−0,283 ; +0,027]), 737 réparations et 795 dégradations ; 0,987190 bit/origine contre 0,987349 pour CUT, sans gain confirmé de direction. Les liens testés ne donnent pas d’avantage exploitable ; ne pas ajuster de nouveaux coefficients sur ce lot.

Sources Bitstamp 2017–21 ; tests d'émissions immuables et de recouvrement, 20 h embargo, 720 TRAIN minimum, 2 000 rééchantillonnages mensuels (seed 20261207). Deux répétitions exactes, aucune réserve. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/grammarbraid_h1.py exotic422/a`.
