# VALID — Les trois grammaires horaires diversifient les erreurs, mais les témoins presque autant

| Même menu de quatre décisions par origine | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Vote causal des grammaires réelles | 56,668 % | 53,812 % |
| Vote des témoins | 56,674 % | 53,515 % |
| Oracle rétrospectif des grammaires | 67,738 % | 70,749 % |
| Oracle rétrospectif des témoins | 67,444 % | 70,609 % |

Ensemble (corps entrelacés, chiralité, phase prix-volume), les grammaires offrent 956 puis 1 483 réparations potentielles sur les erreurs de CUT. Une seule des trois permet la réparation pour 672/956 et 848/1 483 de ces erreurs. **Mais des variantes déphasées ou réfléchies d'égale taille offrent presque le même plafond** : avance de +0,294 [−0,281 ; +0,812] puis +0,140 [−0,357 ; +0,543] point. Le contrôle négatif est plus informatif que l'écart fort entre CUT et l'oracle : beaucoup de choix ne prouvent pas que leur géométrie soit utile. Le vote réel ne se détache pas de CUT, même s'il est descriptivement à +0,004 point sur le second lot. Aucun nouveau 60 % prédit.

8 760 heures par année et quatre vecteurs distincts pour chaque menu. Dates, étiquettes, seuils et sortie CUT identiques. `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py entrelacs.py chiral.py phase.py parent.py loader.py` depuis racine des données gelées ; toutes empreintes contrôlées à la lecture. Aucun cas individuel ni données réservées.