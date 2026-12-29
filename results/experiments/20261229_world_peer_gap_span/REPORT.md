# Monde · La position relative aux pairs n'améliore pas la prédiction combinée à leur dispersion

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Préenregistrement `01fb76ec7dccd8dd6d4b563736f45575491e42c6`, 16 empreintes, 626 fixtures, 184 préfixes, deux replays CPU identiques. 80 scores et 8 oracles. Aucun prix ou vecteur de décisions publié.

| Actif / fenêtre | LAST | LAST-RANK | LAST-GAP | LAST-SPAN | LAST-GAP-SPAN | R/D primaire | Borne vs LAST (pp) | Oracle libre |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,005 | 51,005 | 51,566 | 51,301 | 46/47 | -3,078 | 90,011 |
| BTC 2020–21 | 57,362 | 57,362 | 57,362 | 53,876 | 54,874 | 83/111 | -5,128 | 93,348 |
| ETH 2019 | 56,510 | 56,116 | 56,116 | 56,510 | 53,629 | 78/90 | -7,432 | 91,751 |
| ETH 2020–21 | 55,271 | 53,241 | 53,241 | 55,271 | 48,669 | 163/197 | -10,826 | 92,331 |
| XRP 2019 | 58,100 | 48,688 | 48,688 | 58,100 | 52,255 | 68/93 | -11,558 | 92,262 |
| XRP 2020–21 | 56,684 | 54,463 | 54,463 | 56,684 | 54,638 | 152/159 | -6,674 | 92,543 |
| LTC 2019 | 53,709 | 49,309 | 49,309 | 53,709 | 49,625 | 80/95 | -8,874 | 93,378 |
| LTC 2020–21 | 53,245 | 52,009 | 52,009 | 53,245 | 52,657 | 186/189 | -4,469 | 91,815 |

Aucune égalité avec la médiane des pairs dans TEST (huit fenêtres actifs × années), aucune égalité de dispersion avec sa médiane. Sur origines sans égalité entre cible et pairs, GAP n'est que le rang reparamétré : 0/2/4/6 → 0/1/3/4. Avec égalités aux extrêmes, la bijection cesse ; lissage par taille d'alphabet diffère. LAST-RANK et LAST-GAP ont néanmoins même BA et mêmes agrégats R/D dans les huit fenêtres, ce qui ne suffit pas à prouver identité individuelle. Le SPAN est essentiellement binaire sur le support observé, pas une troisième information d'égalité.

BTC récent : 168/150/0/182/231 occurrences GAP ; 382/0/349 SPAN ; la désynchronisation change 557 codes GAP sur 731, sans budget apparié. Primaire 54,874 % contre LAST 57,362 %, 83R111D, borne −5,128 points ; il dépasse SPAN de 0,999 point brut, borne −0,965. En 2019 +0,296 point contre LAST mais borne −3,078 ; les deux témoins GAP décalés ne prouvent aucun contenu favorable. Aucun primaire ne présente de borne positive vs LAST sur les huit fenêtres. ETH PEER-SIGN 57,646 % contre 55,271 %, borne +0,184 (résultat déjà constaté, 2019 échoue). Le résultat ne généralise pas à d'autres venues. Pas de promotion, pas de retune, réserve fermée.
