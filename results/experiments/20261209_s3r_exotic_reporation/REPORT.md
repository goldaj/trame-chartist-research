# H1-790 REPORATION · Même plafond, rationnements différents

**Source confirmée pour cinq opérations, heure publique non confirmée.** Du 18 au 20 septembre 2019, la Fed de New York octroie chaque jour le même maximum (75 Md$) ; pourtant les titres hypothécaires d'agence concentrent successivement **100 %, 78,8 % et 0 %** des montants refusés. Le 20, les bons du Trésor concentrent **81,8 %** des refus, mais seulement **0,76 %** de leurs propres soumissions sont rejetées. À conserver comme distinction : part des refus et taux de refus ne mesurent pas la même chose.

| Date | Soumissions / plafond | Accepté / soumis | Clôture ET | Dernière mise à jour ET, base actuelle |
|---|---:|---:|---|---|
| 17 septembre | 70,87 % | 100 % | 10:10 | 10:12:59 |
| 18 septembre | 106,73 % | 93,69 % | 08:30 | 08:31:01 |
| 19 septembre | 111,83 % | 89,42 % | 08:30 | 08:31:19 |
| 20 septembre | 100,73 % | 99,27 % | 08:30 | 08:32:22 |
| 23 septembre | 87,67 % | 100 % | 08:30 | 08:30:50 |

Les sommes des trois postes concordent exactement pour les soumissions et les acceptations (10 vérifications). Cinq reverse repos exclus par type, aucune opération à terme ; le 20 est classé overnight par la Fed même si la maturité couvre le week-end. Les jours non ouvrés ne sont pas remplis. Les maxima et horaires se recoupent avec les communiqués des [17](https://www.newyorkfed.org/markets/opolicy/operating_policy_190917), [18](https://www.newyorkfed.org/markets/opolicy/operating_policy_190917a), [19](https://www.newyorkfed.org/markets/opolicy/operating_policy_190918), [20](https://www.newyorkfed.org/markets/opolicy/operating_policy_190919) et [23 septembre](https://www.newyorkfed.org/markets/opolicy/operating_policy_190920) (dates des opérations). Le 17, une panne déplace la clôture initiale de 09:45 à **10:10 ET** ; l'utiliser à la vieille heure situerait le résultat dans la mauvaise heure UTC.

La [FAQ historique](https://www.newyorkfed.org/markets/repo-agreement-ops-faq-191011.html) décrit un résultat publié après l'opération. Le champ `lastUpdated` de la base arrive 50–179 secondes après la clôture, mais ni son fuseau supposé par comparaison, ni sa précision ne prouvent le premier accès public à l'époque. Pas de jointure horaire autorisée sur cette seule base ; les [archives de transactions](https://www.newyorkfed.org/markets/omo_transaction_data) paraissent avec environ deux ans de délai et ne remplacent pas les états agrégés contemporains. Le [rapport Fed](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr918.pdf) note que le premier appel est annoncé après l'essentiel des opérations du matin : son faible remplissage n'est pas une mesure isolée de la demande de dollars.

Reproduire avec la [requête bornée officielle](https://markets.newyorkfed.org/api/rp/results/search.json?startDate=2019-09-17&endDate=2019-09-23) : réponse 10 021 octets, SHA-256 `d6e3772baa284b19a91a591d5c00b0cb6d772a2e1221ac86bd729ffe3271547c`. Deux sorties identiques par `python research/token_grammar/reporation_h1_790.py response.json`. SHA code `43390c4a87a09afb7659853f13c474c090398ece622b3b02387c3b21831e6894`. Pas de republication du JSON source, aucun prix BTC, aucun entraînement, aucune note de prévision. Étape utile suivante : archives contemporaines confirmant un délai, ou fenêtre journalière avec délai vérifié et nombre d'opérations suffisant ; une opération d'urgence n'équivaut pas à une répétition indépendante d'un épisode de stress.

[Protocole](PROTOCOL.md) · [Ratios](metrics.json) · [Script](../../../research/token_grammar/reporation_h1_790.py).
