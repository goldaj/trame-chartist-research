# Découpage J+1 à règle adaptative et préfixe stable

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/7f5b73605036af97ba7ef03ffe26f7ba71bc93c2/results/experiments/20261227_d1_prefix_stable_adaptive_rule/PROTOCOL.md). 42 ajustements/rejeux, empreinte vérifiée, 16388 comparaisons de préfixes réussies, 3449 ms. 2012–2021 seulement, aucune réserve. Chaque coupe est immuable dès sa fermeture ; pas de flush. Règle définie par dernier token fermé, non par réponse future.

| Fenêtre | LAST | FIX2 | FIX4 | DYN état | DYN âge | DYN longueur | SWAP état |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 44.059 | 44.475 | 44.891 | 48.760 | 50.554 | 48.893 | 47.600 |
| 2016–2016 | 53.068 | 51.740 | 47.189 | 53.031 | 55.412 | 53.608 | 48.974 |
| 2017–2017 | 46.597 | 48.107 | 51.927 | 49.763 | 52.234 | 51.882 | 46.752 |
| 2018–2018 | 55.632 | 47.151 | 48.527 | 49.375 | 50.066 | 48.537 | 49.539 |
| 2019–2019 | 51.005 | 51.190 | 50.359 | 47.399 | 50.125 | 49.077 | 48.479 |
| 2020–2021 | 57.362 | 54.683 | 51.080 | 52.327 | 52.450 | 52.226 | 49.888 |

## Découpage et prédiction distincts

- 2020/21 DYN ferme 272 fois contre 365 FIX2, 182 FIX4 et 265 SWAP. Il diffère du témoin SWAP sur 379/731 frontières (FIX2 325, FIX4 304), donc règle dynamique produit bien un autre découpage. Cependant DYN-STATE 52,327 % (138 repairs/173 harms, borne −8,795 pp) est sous LAST57,362 %. DYN-AGE 52,450 %, DYN-LENGTH 52,226 %. FIX2 54,683 % est moins mauvais. Aucun champ de règle ne valide un gain.
- 2017 DYN-AGE 52,234 % avec borne +1,015 pp contre le LAST faible 46,597 %, mais FIX4 fait 51,927 % avec borne +1,800 pp. L'apport de la règle n'est pas isolé et ne se transporte pas en 2018/19/2020–21. En 2015–16, même direction du contraste sur âge mais bornes négatives.
- DYN-STATE et SWAP-STATE occupent 42/80 cellules nominales TRAIN sur chacune des périodes. L'âge seul occupe 8/8. L'alphabet nominal et son lissage sont fixés a priori ; l'incomplétude de support reste un résultat descriptif, aucun ajustement rétrospectif. La famille n'apporte pas de direction démontrée malgré différence de frontières et stabilité causale. Pas de retune sur ce lot.
- Aucun 60 % confirmé, aucune promotion, TWIN non apparié. Données de recherche personnelle historiques, aucun prix, séquence de décisions ou paramètres ajustés diffusés.
