# J+1 : le simple calendrier des jours ouvrés ne reproduit pas l’avantage ponctuel du Nasdaq

Le nombre de jours depuis le précédent lundi–vendredi connu est supérieur à un sur 104 origines dans chacun des deux plis. C'est un *proxy nominal*, sans jours fériés, ni fermeture réellement observée. La fixture vendredi–mardi, le précontrôle UTC et le test de troncature des bougies passent. Les origines restent toutes évaluées.

| BA BTC/USD lendemain | 2020 (366) | 2021 (365) |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Base prix BTC seule | 58,804 % | 54,053 % |
| Prix + âge ouvré nominal | 56,955 % | 54,334 % |
| Prix + jour de semaine | 55,447 % | 54,615 % |
| Âge + interaction prix à la bonne phase | 56,461 % | 55,951 % |
| Âge + interaction retardée de trois jours | 57,988 % | 55,149 % |

Dans le pilote Nasdaq, *prix+âge observé* faisait 59,364 % en 2020 ; le modèle prix seul donne déjà 58,804 % à mêmes jours. Le proxy calendaire nominal ne reproduit pas le point, ce qui ne permet pas non plus de conclure que les jours fériés expliquent l’écart. L'interaction correcte inverse son classement face au témoin retardé entre les deux années ; ses intervalles face à TWIN recouvrent zéro. Pas de preuve qu'une plus grande précision de calendrier suffise à gagner, aucune réserve utilisée. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu après contrôle UTC `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-D1-volume-phase/check.py>`.