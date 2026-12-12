# J+1 · Taux réel 10 ans et or : pas d’amélioration en 2021

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). **66 jours TRAIN** fin 2020, **350 jours appariés** sur les 365 cibles 2021 ; repli sur TWIN dans les 15 cas sans support complet. Les 24 bougies utilisées finissent au plus tard une heure avant l’origine et les trous ne sont pas comblés. Le taux du Trésor utilise une heure de disponibilité simulée (lendemain 06 h UTC) et aucun changement de méthode n'entre dans la variation.

| Lecture sur les 350 mêmes jours | Précision équilibrée |
|---|---:|
| TWIN | **56,356 %** |
| Δ10 ans seul | 54,918 % |
| Or seul | 55,212 % |
| Δ10 ans + or, additif | 54,902 % |
| Δ10 ans × or, avec termes simples | 55,507 % |
| Même interaction, or retardé de 24 h | 55,245 % |
| Écart des rendements BTC/or + taux | 55,196 % |
| Même écart × taux, avec termes simples | 54,951 % |

Le produit corrige 9 erreurs et en crée 12 : **−0,850 point** contre TWIN (IC 95 % par mois **[−2,221 ; +0,592]**). Sur le pli 2021 complet, **54,882 % contre 55,698 %** après repli. Aucun gain établi, ni spécifiquement contre le témoin retardé. Entraînement court : ne pas généraliser à tous les régimes. Précontrôles minuit UTC, trous et préfixe réussis.

BTC/USD Bitstamp, PAXG/USDT Binance, pas le cours de l’or physique. [Binance Vision, agrégats de recherche CC BY-NC-SA 4.0](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Rejeu : `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py DOSSIER_TRESOR DOSSIER_PAXG`. Aucun prix par date ni accès à la réserve.
