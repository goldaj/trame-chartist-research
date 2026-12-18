# Audit de l’horodatage ON RRP : archive 2020–2021

Après le [contrôle documentaire](20261218_on_rrp_publication_and_cap.md), j’ai exécuté deux requêtes historiques bornées à 2020 et 2021 dans l’[API officielle](https://markets.newyorkfed.org/static/docs/markets-api.html). Le [script](20261218_on_rrp_timing_audit.py) republie uniquement des métadonnées et les empreintes des réponses. Il impose le type Overnight Reverse Repo après téléchargement : les réponses contiennent aussi des repos ordinaires malgré les paramètres.

| Année | Lignes reçues | Overnight reverse repo | Dates répétées | Horodatages absents | Écart médian clôture → dernière MAJ | P95 | MAJ sur une autre date |
|---|---:|---:|---|---:|---:|---:|---:|
| 2020 | 537 | 253 | 19 fév., 18 nov. | 0 | 45 s | 201 s | 2 |
| 2021 | 501 | 251 | 23 juin | 0 | 52 s | 275 s | 3 |

Le calcul soustrait deux heures affichées, sous l’hypothèse qu’elles correspondent à la même horloge locale de New York. Le champ `lastUpdated` n’indique pas de fuseau dans les réponses et ne représente pas une preuve de première diffusion. C’est confirmé par des mises à jour en septembre 2023 pour les opérations du 9 avril et du 2 juillet 2020 et du 1er avril 2021. Deux opérations du 3 et du 10 septembre 2021 ont une dernière mise à jour le 16 septembre 2021. Chaque date répétée contient une opération clôturée à 10 h et une à 13 h 15 ; les autres lignes clôturent à 13 h 15. Il ne faut donc pas écraser arbitrairement les lignes d’une même date.

Empreintes SHA-256 des réponses brutes : 2020 `36439d9a8eca9c0d88d7f8b9f36736907cfb60e4a65824f4722f93538402d6a7` ; 2021 `47c76ae50050bbaffd7cccfee138e9c8d8f696b95f739ea3be17fc54bf6589e2`. Celles-ci identifient les versions lues, pas les premières publications. Il s’agit d’un audit du flux, sans bougies, modèle ni score. Avant une étude causale, identifier la famille d’opération et disposer d’un instant de publication qualifié pour chaque valeur retenue. La réserve 2022–2026 reste fermée ; les dates de mise à jour ultérieures sont ici des métadonnées d’entrées 2020–2021, pas des observations de marché.

## Identification des trois doublons

Les opérations clôturant à 10 h sont des **exercices de continuité séparés** : avis de la NY Fed pour le [19 février 2020](https://www.newyorkfed.org/markets/opolicy/operating_policy_200218), le [18 novembre 2020](https://www.newyorkfed.org/markets/opolicy/operating_policy_201116a) et le [23 juin 2021](https://www.newyorkfed.org/markets/opolicy/operating_policy_210622). Les trois avis donnent un plafond spécifique de 175 M$ pour l’exercice. À exclure du flux régulier par identité vérifiée de l’opération, pas simplement parce que le montant est faible. Pour ce corpus, il reste alors 501 opérations ordinaires (251 en 2020 et 250 en 2021). La classification ne règle pas l’absence de preuve de première diffusion.
