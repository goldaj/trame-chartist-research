# D1 : à onze bascules égales, le verrou chronologique ne choisit pas les bonnes dates

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Rejeu exact des mêmes 1 826 jours ; mêmes scores TWIN et verrou. Onze strates mois × sens de TWIN × tertile de marge ; chacune a d’autres dates admissibles. Les 2 000 tirages remplacent onze dates distinctes au total, sans modifier la répartition des sens ni le nombre de bascules.

- Verrou réel : **2 réparations, 9 nouvelles erreurs** ; **−0,415 point** face à TWIN.
- Dates placebo : **4,07 réparations attendues** sous tirage uniforme dans les strates ; médiane **−0,195 pt** de précision équilibrée, quantiles 2,5–97,5 % **[−0,525 ; +0,136] pt**. **96,15 %** des tirages égalent ou dépassent le gain observé.

La perte ne s’explique pas uniquement par le petit nombre de changements : à budget identique, la localisation réelle est faible par rapport à ce témoin. En même temps la médiane placebo est négative, donc onze bascules choisies dans ces strates ne valent pas une correction aléatoire sur tout le calendrier. Le tail inclut les égalités, ne valide aucune p-value et ne prescrit pas de stratégie ; ce n’est ni une mesure Brier du placebo ni un lot indépendant. Rejouer avec le `check.py` original des époques copié en `base.py` (SHA contrôlée). Réserve fermée.
