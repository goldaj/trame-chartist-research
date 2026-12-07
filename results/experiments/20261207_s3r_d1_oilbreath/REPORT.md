# D1-144 OILBREATH

**53,24 %** pour les variations du WTI spot avec contraste de volatilité, sous **54,52 %** pour TWIN, **54,04 %** pour le BTC sur les mêmes jours d'observation et **53,26 %** pour le WTI sans interaction signe × turbulence. Δ vs TWIN −1,279 point, IC95 % mensuel apparié [−3,020 ; +0,754] points. Brier 0,247916 contre 0,247736. 208 décisions changées (11,37 % de masse équilibrée), 15 mois gagnants sur 56 ajustables. Dans cette forme, la masse modifiée ne suffirait pas aux 70 % même si toutes ces modifications étaient correctes.

Les 1 826 clôtures 2017–21 sont conservées ; 1 706 ajustables après minimum de calibration. Réemploi de 1 743 séances EIA/FRED WTI spot avec convention D+10, pas de preuve de vintage point-in-time ; le prix négatif n'est pas tronqué. Ce résultat porte sur un contexte retardé, pas sur la réaction du BTC à la diffusion originale. Fixtures : retard et expiration, trou de jointure, échelle et futur, prix négatif et zéro, absence de fuite depuis les étiquettes. Deux exécutions donnent les mêmes métriques et l'archive privée est identique. Réserves 2022–26 intactes.

[Protocole avant calcul](/research/s3r_d1/PROTOCOL_144_OILBREATH.md) · [Code](/research/s3r_d1/oilbreath_d1_144.py) · [Métriques](metrics.json) · [Archive source publique EIA via FRED](https://fred.stlouisfed.org/series/DCOILWTICO).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.oilbreath_d1_144 --out daily144
```
