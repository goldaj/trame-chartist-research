# H+1 · Taux réel 10 ans × proxy or : 98 corrections et 98 nouvelles erreurs

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). Le taux 10 ans correspond exactement sur les **189 séances** communes entre l'ancienne méthode du fichier comparatif et le XML officiel de 2021 ; la colonne recalculée n'est pas utilisée. **2 117 heures TRAIN**, **8 701 heures appariées** sur les **8 759** cibles de 2021. Une heure de marge pour les bougies ; pour le taux, garde prudente au lendemain 06 h UTC, pas une preuve de réception. Repli commun CUT sur les 58 autres heures.

| Lire sur les mêmes 8 701 heures | Précision équilibrée |
|---|---:|
| CUT | 53,770 % |
| Δ10 ans seul | 53,620 % |
| Or seul | 53,712 % |
| Δ10 ans + or, additif | 53,632 % |
| Δ10 ans × or, avec termes simples | **53,770 %** |
| Même interaction, or retardé de 24 h | 53,680 % |
| Δ10 ans + écart des rendements BTC/or | 53,699 % |
| Δ10 ans × cet écart, avec termes simples | 53,746 % |

Le produit corrige **98 erreurs**, mais en crée **98**. Écart vs CUT pratiquement nul ; IC 95 % par semaine **[−0,306 ; +0,297]** point. L’incertitude recouvre aussi zéro vs additif ou or retardé. Le Brier légèrement meilleur de l'écart de rendements ne suffit pas pour la direction. Le pilote ne justifie pas de promouvoir ces interactions ni d'écarter tout indicateur or/taux dans un autre régime.

BTC/USD Bitstamp, PAXG/USDT Binance, pas un prix physique ni une comparaison USD pure. Dérivés agrégés de recherche non commerciale [Binance Vision, CC BY-NC-SA 4.0](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Rejouer depuis le corpus épinglé par `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py DOSSIER_TRESOR DOSSIER_PAXG`. Empreintes, alignements et préfixe vérifiés. Aucune réserve ni ordre.
