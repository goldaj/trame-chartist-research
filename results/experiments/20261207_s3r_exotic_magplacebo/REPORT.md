# H1-408 MAGPLACEBO — un contrôle extérieur ne bat pas CUT

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/magplacebo_h1.py) · [Agrégats](metrics.json)

[Archives GFZ, Matzka et al., CC BY 4.0](https://doi.org/10.5880/Kp.0001) : 8 768 plages de trois heures en 2019–2021, zéro trou. 24 120 origines ajustées, 33 mois et 8 041 plages distinctes. Retard simulé de 45 jours après la fin des plages, sans preuve de millésime au moment des observations. Le contrôle secondaire est décalé encore de sept jours, préservant la semaine et l'heure mais pas l'alignement d'événement. Ni l'un ni l'autre ne représente un flux temps réel.

Précision équilibrée sur les 43 800 origines, repli CUT hors support : mélange **55,675 %**, capteur seul **55,696 %**, témoin ancien **55,683 %**, prix seul **55,665 %**, **CUT 55,714 %**. Différence mélange vs CUT −0,040 point (IC95 mensuel [−0,091 ; +0,011]), 62 décisions réparées et 79 dégradées. Le léger écart face à prix seul (+0,010 point, IC [−0,018 ; +0,041]) est inférieur au placebo ancien. Pas de preuve d'un signal ni raison d'optimiser la piste géomagnétique. Ce résultat négatif ne valide pas en soi d'autres capteurs.

Fixtures aux bornes, trou et futur ; 20 h embargo et 720 TRAIN minimum, 2 000 rééchantillonnages mensuels (seed 20261207), deux exécutions identiques, réserve fermée. Empreintes dans les agrégats. Commande depuis la racine des données reproduites : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/magplacebo_h1.py exotic408/a`, avec `exotic407/private/now.wdc` et les deux nouveaux WDC `exotic408/private/now2020.wdc` et `now2021.wdc`.
