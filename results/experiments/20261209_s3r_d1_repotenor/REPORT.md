# D1-706 REPOTENOR · Les flux du jour et le stock divergent

**Le total quotidien masque une inversion de demande.** Le 26 septembre 2019, les montants octroyés augmentent de **46,8 %** par rapport à la veille, tandis que les soumissions overnight reculent de **45,5 %**, malgré un plafond relevé. L'adjudication à 14 jours explique la divergence comptable. Le 30, miroir partiel : octrois −11,4 %, demande overnight +179,7 %. Ce n'est pas une prédiction BTC : le seul résultat est un contrôle des données.

| Sept. 2019 | Demande overnight / plafond | Demande à terme / plafond | Octrois du jour, indice 24 = 100 | Encours reconstitué, indice 24 = 100 | Part à terme de l'encours |
|---|---:|---:|---:|---:|---:|
| 24 | 106,9 % | 206,7 % | 100,0 | 100,0 | 28,6 % |
| 25 | 122,6 % | — | 71,4 | 100,0 | 28,6 % |
| 26 | 50,1 % | 121,3 % | 104,9 | 133,4 | 64,2 % |
| 27 | 22,7 % | 81,7 % | 68,3 | 154,0 | 86,0 % |
| 30 | 63,5 % | — | 60,5 | 192,9 | 68,6 % |

Cinq overnight, trois à terme, cinq reverse repos exclus. Les restitutions des montants soumis/acceptés depuis les catégories concordent 16/16 fois. Le vendredi 27 est overnight (trois jours calendaires) et une opération distincte dure 14 jours. Un « — » signifie qu'aucune adjudication à terme n'a lieu ce jour-là ; cela ne met pas son **encours** à zéro. L'encours ici est le principal des **opérations observées**, date de règlement ≤ jour < maturité. Pas un montant officiel de bilan ni un flux net de toutes les opérations de la Fed. La clôture, la mise à jour et l'accès public sont trois horloges distinctes ; la confirmation du dernier manque toujours.

La [communication du 23 septembre](https://www.newyorkfed.org/markets/opolicy/operating_policy_190923) cadre le premier overnight et le premier terme à 75 et 30 Md$. Le [rapport Fed](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr918.pdf#page=26) atteste la hausse annoncée le 25 à 100 et 60 Md$ ; le [relevé d'enquête Fed](https://www.newyorkfed.org/medialibrary/media/markets/survey/2019/dec-2019-spd-results.pdf#page=9) confirme les 30/60/60 Md$ aux trois échéances 14 jours. Utiliser à terme une comparaison distincte de demande/plafond, flux et encours, plutôt qu'un total ou une étiquette « liquidité ».

[Collecte d'initialisation 17–23](https://markets.newyorkfed.org/api/rp/results/search.json?startDate=2019-09-17&endDate=2019-09-23) · [Collecte 24–30](https://markets.newyorkfed.org/api/rp/results/search.json?startDate=2019-09-24&endDate=2019-09-30) (13 514 octets). Empreintes des deux réponses dans [metrics](metrics.json), script `53fbf4fc77de29c2c3be93fdbd1d4fcd8a56a61bfacf30ff0540b39435c5797b`. Deux exécutions identiques de `python research/token_grammar/repotenor_d1_706.py first.json second.json`. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/repotenor_d1_706.py). Les résultats bruts ne sont pas redistribués. Pas d'imputation le week-end, aucun prix BTC, aucun entraînement, aucune ouverture de réserve.
