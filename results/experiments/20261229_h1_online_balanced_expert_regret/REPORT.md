# H+1 · Retour du vrai token : les quatre votes pondérés restent exactement LAST

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 SHA d'archives Bitstamp contrôlés ; 35 têtes parent, 19 signatures distinctes sur TRAIN/CAL. 86 scores/rejeux (70/70 BA parent reproduites, 16 nouveautés), 26 825 fixtures, 364 préfixes des caractéristiques et 132 préfixes de routage avec label courant inversé ; deux reprises identiques en 4,516 et 4,511 s. Deux fenêtres de 1 335 cibles, même initialisation CAL indépendante (pas de continuité fictive pendant les mois manquants). Réserve fermée.

| Bras | Août–sept. 2019 | Nov.–déc. 2019 |
|---|---:|---:|
| LAST | 54,954 | 57,019 |
| COUNT8 | 55,268 | 57,022 |
| EQUAL | 54,954 | 57,019 |
| CAL-BEST | 54,833 | 57,164 |
| EWA-97 | 54,954 | 57,019 |
| EWA-995 | 54,954 | 57,019 |
| EWA-97-DELAY7 | 54,954 | 57,019 |
| EWA-995-DELAY7 | 54,954 | 57,019 |
| WIN-97 | 53,479 | 57,123 |
| WIN-97-DELAY7 | 54,022 | 57,148 |

Les quatre votes pondérés par pertes passées, avec deux décroissances et deux délais, ainsi que le vote égal ont **exactement les mêmes 2 670 décisions que LAST** sur les deux fenêtres. Le retour après chaque bougie n'est donc pas un nouveau signal directionnel dans cette construction. Le meilleur expert CAL (GAP-LAG7) fait 54,833 et 57,164 %, borne appariée récente −0,531 point contre LAST. Le meilleur expert dynamique WIN-97 récent 57,123 % (4 réparations/44 dommages en classe 0, 43 réparations/3 dommages en classe 1), borne −0,976 point ; avec retard7, 57,148 % mais 3R/53D en classe 0, 54R/4D en classe 1, borne −1,069 point. À la première fenêtre, les deux winners chutent à 53,479 et 54,022 %. Aucun des 16 résultats n'a de borne positive contre LAST ou d'atteinte nominale de 60 %. Le léger gain récent du winner résulte d'une compensation des classes et ne se transporte pas.

**Conclusion.** Comme le [J1 du même soir](../20261229_d1_online_balanced_expert_regret/REPORT.md), la sélection à partir des seules pertes passées ne transforme pas le riche menu d'experts en capacité prospective. Ici, cinq bras sur huit sont rigoureusement immobiles malgré la mise à jour des poids. Ni le délai de sept heures (qui n'est pas sept jours), ni la sélection dure n'apportent de gain robuste. Il faut distinguer variations de poids, changement de token, et correction nette. Ne pas retoucher les paramètres sur ces fenêtres. Aucun candidat promu, aucun ordre, prix ou sortie par origine publié.
