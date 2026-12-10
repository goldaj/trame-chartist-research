# H1-1074 · QUATRE PHRASES SANS ARBRE
Première violation de la condition des quatre points L1 : **29 679 / 43 800 origines (67,76 %)**. Le témoin déphasé ferme 29 722 fois (+43), et le sous-cas exactement deux séparations 29 377 fois. Les fixtures à histogrammes intra-phrase égaux donnent des verdicts distincts et les préfixes ne changent jamais après observation future.
 
| Bras, TRAIN 2013–16 | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Frontière complète | 55,696 % |
| Durée seulement | 55,694 % |
| Poids déphasés à frontière identique | 55,680 % |
| Fermeture déphasée | 55,730 % |
| Deux séparations exactement | 55,680 % |
| Histogramme | 55,698 % |

Le complet déplace 126 décisions face à CUT. Écart −0,018 point, IC mensuel 95 % [−0,073 ; +0,035] ; face au masque apparié, +0,017 point [−0,027 ; +0,062]. Le déphasage dépasse légèrement CUT sur un seul TRAIN mais retombe à 55,656 % sur 2015–16, et ne constitue pas un gain retenu. Le complet obtient 55,704 % sur 2015–16 et 55,497 % sur 2012–16. Deux rejeux identiques même aux prédictions locales, cas et prix non publiés, réserve fermée.
 
`PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/quartet_h1_1074.py /tmp/trame-h1074a`.
