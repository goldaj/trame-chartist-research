# À J+1, la correction repo reste sous TWIN même quand elle est sélective

[Protocole](PROTOCOL.md) · [Code](check.py). `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py <cache de l'audit VALID>`. Archives et cohorte de référence épinglées ; précontrôle clôtures BTC minuit UTC avec H1. Publication calculée à 16 h ET sur la prochaine séance observée, approximation conservatrice sous le calendrier usuel. Exclusions partagées (contingence et absence au retard). TRAIN 433 jours. MONITOR 498 jours couverts (251 en 2020, 247 en 2021), dont 225 retenus par la marge préspécifiée de ±0,02 autour du seuil. La cohorte MONITOR intégrale, sans intervention hors masque, compte 730 jours.

| Bras | Précision équilibrée sur 498 jours | Brier | Sur les 730 jours |
|---|---:|---:|---:|
| TWIN | 57,993 % | 0,24432 | 56,403 % |
| Horloge | 49,254 % | 0,25124 | 50,579 % |
| Médianes | 50,000 % | 0,40784 | 49,855 % |
| Tout | 50,000 % | 0,43217 | 49,855 % |
| Retardé | 50,000 % | 0,38311 | 49,855 % |
| Horloge sélective | 52,546 % | 0,24666 | 52,839 % |
| Tout sélectif | 55,853 % | 0,31872 | 54,487 % |
| Retardé sélectif | 55,853 % | 0,29725 | 54,487 % |

Le modèle complet sélectif répare 44 erreurs et en introduit 68. Il donne exactement les mêmes directions que le témoin retardé sur ce lot (les deux bras non sélectifs donnent une classe unique sur MONITOR, d'où les mêmes directions après restriction à la même marge). Deux années sous TWIN, pas de signal directionnel actuel distinct. L'ajustement à l'intérieur de TRAIN atteint 60,164 % pour le retardé, mais **50,000 % hors TRAIN** : ne pas traiter le score d'ajustement comme un candidat confirmé, ni retuner sur ces années. Une calibration hors régime ou une autre source serait une expérience différente. Aucun cours ni prévision par jour publié ; réserve fermée.
