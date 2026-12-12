# Durée de dispersion des stablecoins : signal sur 26 jours seulement

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu CPU : `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py <archive du pilote H1>`. Six ZIP Binance Vision épinglés dans le code ; 24 fermetures horaires UTC avec volume pour chaque paire dans chaque journée, plus la journée précédente complète pour le témoin. Les deux jours précèdent strictement la cible quotidienne BTC, vérifiée à partir de H1. TRAIN mars 2020, **28 jours** ; MONITOR décembre 2021, **26 jours**, mêmes origines pour les six bras. La cotation commune reste USDT.

| Bras | Précision équilibrée | Brier | Corrections / nouvelles erreurs vs TWIN |
|---|---:|---:|---:|
| TWIN | 57,738 % | 0,25644 | 0 / 0 |
| Biais seul | 55,357 % | 0,25416 | 4 / 4 |
| Dernière heure | 32,143 % | 0,25626 | 3 / 9 |
| Fraction des heures | **63,095 %** | 0,24858 | 5 / 3 |
| Dernière heure et fraction | 47,024 % | 0,24490 | 5 / 7 |
| Même contenu retardé | 51,786 % | 0,25810 | 3 / 4 |

Le **63,10 % exploratoire équivaut à deux corrections nettes** sur un seul mois. Il ne valide pas 60 % à J+1 : pas de cohorte complète, pas de borne inférieure indépendante, ni de reproduction. Le pilote **reste gelé sans retoucher la bande, le coefficient ou la durée** ; toute vérification future utilisera des dates non employées par ce modèle, fixées avant comparaison et hors réserve. La combinaison a un Brier plus bas mais une direction bien moins précise ; ne pas confondre les deux métriques. Aucune promotion ni réserve ouverte.

Statistiques dérivées de [Binance Vision](https://github.com/binance/binance-public-data/blob/master/README.md), recherche non commerciale, CC BY-NC-SA 4.0, [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Aucun cours brut ou prévision individuelle publiée.
