# H+1 : la réponse aux chocs de volume n’améliore pas CUT

Deux heures connues après chaque choc, dans la fenêtre déjà close, contre un témoin constitué de deux heures connues **avant** chaque choc. Le choc qualifie 6 603 et 5 821 des 8 759 origines ; le témoin garde les chocs, leur sens et leur position. Une fixture à volume constant sauf le pic vérifie l'opposition des deux réponses ; la troncature du flux confirme l'absence de donnée après l'origine.

| BA | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,825 % | 53,813 % |
| Commun | 56,668 % | 53,515 % |
| Réponse post-choc | 56,645 % | 53,584 % |
| Témoin pré-choc | 56,693 % | 53,402 % |

Post-choc contre CUT : 82/98 puis 104/124 réparations/dégradations, −0,181/−0,229 point. Face au témoin, −0,048 point en 2020, +0,182 en 2021 (intervalle de ce second écart [+0,011 ; +0,366]). Le contraste tardif vient en partie de la faiblesse du témoin : le même candidat reste derrière CUT et sa différence avec la base commune n'est pas nette. Aucun gain reproduit, ni score confirmatoire. [Protocole](PROTOCOL.md), [métriques](metrics.json) ; rejouer `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-H1-visibilité/check.py>`.