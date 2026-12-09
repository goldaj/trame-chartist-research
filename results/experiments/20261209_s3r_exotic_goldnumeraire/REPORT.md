# H1-803 GOLDNUMERAIRE · Lire Bitcoin en onces d'or
 
**54,187 %** avec la grammaire lue en onces PAXG contre **54,108 %** avec la même grammaire en USDT et **54,276 %** pour CUT sur les mêmes 10 041 heures. Le ratio relève le score de **+0,080 point** contre les mêmes champs en USDT (IC95 % par mois **−0,104 à +0,242**), et reste sous CUT. Ce n'est pas un gain établi.

Même Bitcoin, autre unité : `BTC/PAXG = (BTC/USDT)/(PAXG/USDT)` sur la même place Binance. Chaque PAXG est adossé à une once troy d'or fin selon [Paxos](https://www.paxos.com/assets/paxg), mais son prix de marché n'est pas le fixing LBMA ni une mesure directe de l'or physique. Le quotient annule la devise de cotation dans les unités, pas d'éventuels décalages de transactions. **La variable à prévoir reste la direction du BTC/USD Bitstamp.** Les comparaisons portent sur les mêmes origines et pas sur un changement de définition de la cible.

| Lecture | H+1 apparié | Brier | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| CUT | 54,276 % | 0,247678 | — |
| BTC/PAXG | 54,187 % | 0,247596 | 155 / 163 |
| BTC/USDT | 54,108 % | 0,247525 | 184 / 200 |
| Or seul | 53,945 % | 0,247727 | 78 / 111 |
| BTC et or séparés | 54,118 % | 0,247584 | 192 / 207 |
| Ratio, or retardé de sept jours | 54,030 % | 0,247583 | 154 / 178 |

Le changement de dénominateur modifie le signe du dernier mouvement connu dans 1 236 sur 11 317 fenêtres complètes (**10,92 %**), mais cela ne rend pas le mouvement suivant plus prévisible. Dernière clôture d'entrée deux heures avant l'origine, dernier cours d'or vieux d'au plus une heure dans la fenêtre éligible. Global avec repli CUT : 55,693 % contre 55,714 % CUT. [Version J+1](../20261209_s3r_d1_goldnumeraire/REPORT.md).

Source : [archives spot Binance](https://github.com/binance/binance-public-data/blob/master/README.md), 16 ZIP horaires PAXG/USDT de septembre 2020 à décembre 2021 dans `gold803/source`, avec CHECKSUM (552 059 octets). [Listing officiel](https://www.binance.com/fr/support/announcement/detail/a8971e79c00f4350b1ab27c449e1f049) : PAXG/USDT à partir du 28 août 2020. 11 661 heures d'or à volume positif, 4 barres sans volume, 5 rejetées par les contrôles d'intégrité temporelle ou OHLC. Tolérance d'âge maximale 6 heures, aucun remplissage depuis le futur ; empreintes BTC/USDT et PAXG/USDT dans les métriques. Les rangs et rendements rapportés à la somme des variations absolues utilisent uniquement les clôtures disponibles. Même seuil BTC et modèles fixés avant essai. Fenêtre exploratoire courte, aucune validation indépendante, réserve 2022–26 fermée. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat par observation publié.

[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/goldnumeraire_803_719.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/goldnumeraire_803_719.py H1 gold803/a`.
