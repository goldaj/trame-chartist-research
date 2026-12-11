# WORLD — Ne pas confondre annonce et première édition EIA

[L’annonce du 11 octobre 2016](https://www.eia.gov/todayinenergy/detail.php?id=28292) précise que les identifiants et libellés de données restent les mêmes malgré le changement de définition, et renvoie à un historique recalculé. Son lien aboutit aujourd’hui au [site de tests EIA réutilisé pour des modifications ultérieures](https://www.eia.gov/petroleum/supply/weekly/testsite.php). Le fichier recalculé d’origine n’a pas été vérifié ; ne pas le remplacer par une série moderne ni l’ajouter à un passé antérieur.

Avec la convention prudente existante, la **métadonnée d’annonce** entre au plus tôt le 12 octobre à 06 UTC pour H+1, 13 octobre à 00 UTC pour J+1. Une **observation effectivement publiée dans la nouvelle définition**, prise dans le [PDF du 13 octobre](https://www.eia.gov/petroleum/supply/weekly/archive/2016/2016_10_13/pdf/table1.pdf), entre le 14 à 06 UTC ou le 15 à 00 UTC. Il ne s’agit pas d’heures officielles d’annonce. Le code teste qu’aucune valeur de l’historique non vérifié n’est jamais admise. Deux relectures identiques, aucun ajustement.

Reproduction : `node research/trame_parallel/world_eia_definition_clock.js`.
