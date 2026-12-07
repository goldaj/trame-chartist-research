# H1-215 CALENDARFOLD : le changement de mois ne bat pas CUT

**55,645 %** contre **55,714 %** (−0,069 point ; intervalle apparié [−0,250 ; +0,103] point). Faux calendrier à 14 jours : 55,625 %. Sans calendrier : 55,632 %. Brier du candidat 0,245573 contre 0,245642 ; le témoin sans calendrier obtient 0,245579. Aucune valeur directionnelle n'est attribuable au passage du mois.

43 800 origines, dont 42 384 ajustables ; 1 419 décisions changent (3,24 % pondérés), dont 263 parmi les 5 760 origines proches d'un vrai bord. Une partie des changements vient des deux termes simples communs hors bord. Seuls 23 des 58 mois ajustables dépassent CUT. Le bord civil testé n'est ni une date d'expiration observée ni une mesure des flux de fin de mois.

[Protocole avant score](../../../research/s3r_exotic/PROTOCOL_215_CALENDARFOLD.md) · [Code](../../../research/s3r_exotic/calendarfold_h1_215.py) · [Agrégats et empreintes](metrics.json). Deux exécutions identiques ; passage de date, causalité et trous OK. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.calendarfold_h1_215 --out exotic215`. Réserves 2022–26 intactes.