# J+1 : l’excursion entre deux cotations ne relève pas TWIN

[Protocole avant ajustement](PROTOCOL.md) · [Code](check.py) · [Définition, sources et empreintes de la coupe](../20261211_gram_async_excursion/REPORT.md). Bitstamp H1 + calendrier de cotation GBTC 2019–2021 ; pas de cours GBTC injecté, pas de CFD Hyperliquid. Précontrôle « minuit » et vérification de la cible sur les 1 826 clôtures ; 490 exemples d'entraînement et 249 jours 2021 appariés (52 semaines). Les données réservées ne sont pas ouvertes.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées | IC 95 % du gain sur TWIN (pts) |
|---|---:|---:|---:|---:|
| TWIN | **58,258 %** | 0,248529 | 0 / 0 | – |
| Durée seulement | 56,755 % | **0,248090** | 25 / 29 | [−7,12 ; +4,30] |
| Signe terminal | 54,725 % | 0,249290 | 21 / 30 | [−8,71 ; +1,97] |
| Excursion inversée | 51,328 % | 0,249955 | 12 / 29 | [−11,89 ; −1,71] |
| Excursion | **50,624 %** | 0,249613 | 24 / 42 | [−13,54 ; −1,60] |

La représentation modifie réellement certaines trajectoires mais n'identifie pas les erreurs utiles à J+1. Le témoin durée seulement ne fait pas mieux en direction. Ne pas retoucher cette configuration sur 2021. TWIN **58,258 %** concerne seulement le support des séances appariées, pas la référence complète de **54,521 %**. Aucun accès à la réserve ni ordre. Pilote auxiliaire hors numérotation et sans admission automatique au registre.

Rejeu : `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python results/experiments/20261211_d1_async_excursion_pilot/check.py results/experiments/20261211_gram_async_excursion/check.py FICHIER_GBTC_BORNE`.