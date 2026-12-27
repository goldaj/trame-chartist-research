# Décomposition de dérive des grammaires fixes J+1

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/f4dfa9a9491d2de1f6b6c5497fc7e26e3774218c/research/glass_ceiling/20261227_d1_fixed_grammar_drift_decomposition/PROTOCOL.md), fixtures PASS, 3 ajustements TRAIN 2012–14 (1087 origines), 12 replays diagnostiques 2015–2021. Pas de nouvelle sélection. Prix non publiés, réserve fermée.

| TEST | n | LAST BA % | BAG BA % | WORD BA % |
|---|---:|---:|---:|---:|
| 2015–2015 | 365 | 44.059 | 55.986 | 46.101 |
| 2017–2017 | 365 | 53.403 | 47.288 | 50.806 |
| 2019–2019 | 365 | 48.995 | 53.794 | 55.624 |
| 2020–2021 | 731 | 42.638 | 50.398 | 51.715 |

Un modèle fixe différent du LAST de chaque période ne doit pas être comparé à la référence TWIN non appariée. Le LAST entraîné une fois avant 2015 est faible en 2015 et 2020/21, et reste volontairement inchangé. Le gain relatif ne signifie pas bonne performance absolue.

## Décomposition exacte

Pour cellule z, u=(p(z|0)+p(z|1))/2, r=(p(z|1)−p(z|0))/(p(z|0)+p(z|1)). Avec décisions d_f,d_last∈{−1,+1}, gain BA=½Σ u r (d_f−d_last). Sur support commun, l'identité produit u_B r_B−u_A r_A=(u_B−u_A)(r_A+r_B)/2+(u_B+u_A)(r_B−r_A)/2 sépare composition et association équilibrée ; hors support commun, comptabiliser la contribution directement sans inventer r. Vérification numérique à 1e−12 du score et décomposition, quatre contrôles synthétiques.

| Contraste | Périodes | Variation gain pp | Composition pp | Association pp | Hors support pp | Cellules communes | Masse hors support A/B % |
|---|---|---:|---:|---:|---:|---:|---:|
| BAG vs LAST | 2015→2020 | -4.168 | -0.979 | -3.189 | 0.000 | 13 | 0.000 / 0.552 |
| BAG vs LAST | 2017→2019 | 10.915 | -0.314 | 11.567 | -0.338 | 14 | 0.338 / 0.000 |
| WORD vs LAST | 2015→2020 | 7.035 | -2.244 | 9.955 | -0.676 | 181 | 4.404 / 16.651 |
| WORD vs LAST | 2017→2019 | 9.226 | -0.839 | 5.248 | 4.817 | 135 | 20.273 / 35.350 |

## Interprétation

- BAG 2015→2020/21 perd 4,168 pp de gain relatif qui était de +11,928 pp ; effet association −3,189 pp, composition −0,979 pp, hors support nul. 2017→2019, variation de +10,915 pp dominée par association +11,567 pp ; composition légèrement négative. Même clé et même décodeur ; simple changement de fréquence des cellules n'explique pas l'essentiel des variations observées.
- WORD : association est aussi le terme principal 2015→2020/21 (+9,955 pp), compensée par composition −2,244 et hors support −0,676. Cependant 2017→2019, hors support contribue +4,817 pp et la masse hors support approche 35,350 % en 2019. On ne peut pas attribuer toute variation à une dérive d'association sur des états récurrents. Rareté et association sont deux mécanismes.
- Il s'agit de composantes d'une identité descriptive entre distributions empiriques rééquilibrées, pas de causes établies. Les associations par cellule peuvent être bruyantes, en particulier WORD, le changement de composition dépend du contre-factuel symétrique choisi. Pas de test statistique ni d'apprentissage du routeur post hoc, pas de prévision individualisée. 
- Priorité : évaluer la stabilité conditionnelle sur blocs et contextes récurrents avant complexification, et mesurer masse hors support à part. Aucun 60 % confirmé. Décompte séparé de 3 fits et 12 diagnostics, pas une nouvelle famille ou un gain. 
