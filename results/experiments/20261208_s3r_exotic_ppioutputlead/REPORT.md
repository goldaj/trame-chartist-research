# H1-614 · PPIOUTPUTLEAD

Prix à la production BLS (PPI : demande finale) et production physique Fed G.17 sont deux publications différentes. Sur les quatre mois de référence fixés, le PPI paraît **de 49 à 169 heures** avant la première origine horaire admissible G.17, à marge d’une heure identique depuis chaque embargo annoncé. Valeurs initiales, pas de consensus ni horloge de réception observée.

| Mois | PPI total | Biens | Services | Hors alim., énergie et marges commerciales | G.17 total | Écart des origines |
|---|---:|---:|---:|---:|---:|---:|
| [2021-08](https://www.bls.gov/news.release/archives/ppi_09102021.htm) | +0,7 % | +1,0 % | +0,7 % | +0,3 % | [+0,4 %](https://www.federalreserve.gov/releases/g17/20210915/g17.pdf#page=1) | 121 h |
| [2021-09](https://www.bls.gov/news.release/archives/ppi_10142021.htm) | +0,5 % | +1,3 % | +0,2 % | +0,1 % | [-1,3 %](https://www.federalreserve.gov/releases/g17/20211018/g17.pdf#page=1) | 97 h |
| [2021-10](https://www.bls.gov/news.release/archives/ppi_11092021.htm) | +0,6 % | +1,2 % | +0,2 % | +0,4 % | [+1,6 %](https://www.federalreserve.gov/releases/g17/20211116/g17.pdf#page=1) | 169 h |
| [2021-11](https://www.bls.gov/news.release/archives/ppi_12142021.htm) | +0,8 % | +1,2 % | +0,7 % | +0,7 % | [+0,5 %](https://www.federalreserve.gov/releases/g17/20211216/g17.pdf#page=1) | 49 h |

En septembre 2021 les prix progressent mais la production baisse, un désaccord qui ne peut être encodé qu’après la seconde annonce. Le titre d’août (+0,7 %) et celui de septembre (+0,5 %) apparaissent tous deux à +0,6 % seulement dans l’édition de décembre parmi les éditions contrôlées. Ni le mois observé ni un téléchargement rétrospectif ne permettent de dater l’information. Ce mélange est un candidat macro supplémentaire, non un signal mesuré. Aucun fit ; réserve fermée.

Deux replays déterministes : `python -m research.token_grammar.ppioutputlead_h1`. [Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/ppioutputlead_h1.py)
