# J+1 : changer la perte d’optimisation ne règle pas la direction

Mêmes quatre entrées de prix, dates 2020/21, score TWIN et seuil natif reproduits. Correcteur ridge d'origine comparé à deux correcteurs logistiques : perte équilibrée par classe centrée sur la marge au seuil, ou perte ordinaire centrée sur la probabilité TWIN. La demi-correction est appliquée avant le seuil natif, jamais déplacé. Vérification du marqueur de minuit, des cibles TRAIN et du retour de la correction zéro. Les scores de perte TRAIN des deux objectifs ne se comparent pas directement.

| BA BTC/USD lendemain | 2020 (366) | 2021 (365) |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Ridge uniforme | 58,804 % | 54,053 % |
| Logistique équilibrée au seuil | 58,890 % | 54,868 % |
| Logistique ordinaire | 58,567 % | 55,430 % |

L'écart équilibré à TWIN est +2,238 points en 2020 ([+0,160 ; +4,556]) mais −0,829 en 2021 ([−3,920 ; +1,907]). Par rapport au ridge, les intervalles traversent zéro pour les deux années ; la variante ordinaire 2021 perd moins de direction mais ne bat pas TWIN. Les probabilités des deux variantes améliorent Brier dans les deux plis, sans bénéfice directionnel reproduit. Aucune réserve ni seuil changé. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu après contrôle UTC `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-poids/check.py> <pilote-phase/check.py>`.