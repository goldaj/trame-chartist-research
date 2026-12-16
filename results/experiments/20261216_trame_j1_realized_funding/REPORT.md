# BTC J+1 : variation du funding réalisé sous TWIN

[Protocole](PROTOCOL.md) · [Collecteur](fetch.py) · [Code](run.py) · [Agrégats et empreintes](metrics.json)

Sur **532 jours communs**, la variation des montants de funding réalisés à délai simulé de 6 h atteint **52,164 %** de précision équilibrée contre **56,208 %** pour TWIN (−4,044 points, 67 corrections et 97 nouvelles erreurs). Le témoin à 14 h prend les mêmes décisions sur ce lot, avec des probabilités légèrement différentes. Le témoin permuté fait mieux que les deux bras réels.

| Prévision BTC J+1 | S2 2020 (175 j) | 2021 (357 j) | Ensemble |
|---|---:|---:|---:|
| TWIN | 55,711 % | 56,099 % | 56,208 % |
| Niveau, âge et rendement seul | 53,986 % | 50,857 % | 52,131 % |
| Variation, 6 h | 53,518 % | 51,143 % | 52,164 % |
| Variation, 14 h | 53,518 % | 51,143 % | 52,164 % |
| Variation permutée par semaines | 54,721 % | 53,121 % | 53,917 % |

L’intervalle apparié par blocs de sept jours à 95 % du gain contre TWIN est **[−8,379 ; +0,233] points**. Ajustement sur 175 jours avec les labels connus avant le premier MONITOR, seuil TWIN d’origine `p > prior` appliqué sans modification. Les 24 archives de 2020–2021 sont vérifiées ; le fichier de contrôle de déc. 2019 n’a pas été obtenu, donc aucune valeur n’est comblée à ce bord. Le témoin semaine à semaine conserve le jour de semaine au sein de chaque segment. La couverture commune est de 96,2 % en TRAIN, 95,1 % au S2 2020 et 97,8 % en 2021.

**Pas de gain directionnel.** On teste ici la variation des taux, pas un calendrier ni une preuve de l’heure de réception. Aucun accès à 2022–2026. Rejouer `python3 fetch.py ARCHIVES` puis `OPENBLAS_NUM_THREADS=1 python3 run.py ARCHIVES BITSTAMP_M1 REFERENCE_TWIN`.