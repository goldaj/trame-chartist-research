# Adjudications à J+1 : petit gain sur le lot complet, dépendant de 2021

[Protocole](PROTOCOL.md) · [Code](check.py). `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py <archive 26 semaines>`. Empreintes du [panel Treasury](../20261212_d1_treasury_26week_archive/REPORT.md) et de la cohorte BTC vérifiées. 12 originaux corroborés, dates des autres résultats inférées du nom R_ et garde au lendemain 00 h ET ; pas d'horodatage exact. Clôtures UTC précontrôlées par H1. TRAIN 155 journées avec publication, MONITOR 105 (53 en 2020, 52 en 2021).

| Bras | 105 jours couverts | 2020 (53) | 2021 (52) | 730 jours MONITOR, repli TWIN ailleurs | Brier sur 730 |
|---|---:|---:|---:|---:|---:|
| TWIN | 51,190 % | 54,876 % | 46,327 % | 56,403 % | 0,24645 |
| Calendrier + réouverture | 55,952 % | 48,994 % | 61,094 % | 56,930 % | 0,24584 |
| + demande / servi | 58,730 % | 56,347 % | 58,921 % | **57,408 %** | 0,24561 |
| + part/taux d'acceptation indirects | 57,540 % | 48,684 % | 64,993 % | 57,106 % | 0,24601 |
| Contenu précédent | 56,746 % | 53,947 % | 58,096 % | 56,904 % | 0,24737 |

Le modèle de demande/servi répare 20 erreurs et en ajoute 13. Le modèle complet répare 21, ajoute 17, et dépasse 60 % **uniquement sur 52 origines en 2021**, où TWIN est exceptionnellement bas et le calendrier seul atteint 61,09 %. Ce modèle complet chute à 48,68 % en 2020. Les deux configurations restent gelées à titre exploratoire, aucun dépassement de 60 % sur lot complet ni promotion. Sur les 1 826 jours de référence, un oracle parfait sur les seules 260 origines couvertes pourrait corriger 120 erreurs et porter 54,521 % à **61,199 %** : une borne de couverture, pas une performance. Poursuivre par le contrôle en blocs du bras simple, distinguer calendrier vs valeur et vérifier la dépendance de l'horloge, sans ajuster ces paramètres sur MONITOR ni accéder à la réserve.
