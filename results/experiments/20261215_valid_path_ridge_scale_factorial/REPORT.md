# BTC J+1 : remettre les colonnes à l’échelle ranime le gabarit, sans le rendre utile

Le rejeu reproduit exactement les BA, Brier et bascules publiés avec le plancher d’origine. Toutes les colonnes des correcteurs (5 ou 9 selon le bras) étaient sous le plancher sur chacun des deux TRAIN. La remise à l’échelle TRAIN change le verdict sur la **sensibilité du décodeur** : le gabarit infléchit maintenant 17 décisions en 2020 et 10 en 2021 par rapport au résumé sans coupe soumis à la même normalisation. Mais le verdict prédictif reste négatif.

| BA BTC/USD lendemain | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Résumés normalisés sans coupe | 59,752 % | 54,320 % |
| Coupe midi normalisée | 59,752 % | 53,772 % |
| Gabarit de veille normalisé | 58,482 % | 53,210 % |
| Gabarit inversé normalisé | 58,719 % | 54,080 % |

Le gabarit normalisé perd contre le résumé apparié **−1,270 / −1,110 point**, et ne bat pas le gabarit inversé. Les IC appariés contre le résumé traversent zéro. Le résumé monte 2020 mais échoue à répliquer ; ce n’est ni un 60 % ni une recommandation de supprimer le plancher partout. L’utilité du plan factoriel : séparer « on a supprimé l'effet par la pénalisation » de « l'information n'améliore pas ce score sur ce test ».

[Protocole](PROTOCOL.md) · [compteurs](metrics.json) · même source, même origine UTC et même seuil natif que [le pilote](../20261215_d1_path_template_break/REPORT.md), sans réserve ni données individuelles. Exécution : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py` depuis le miroir de calcul.
