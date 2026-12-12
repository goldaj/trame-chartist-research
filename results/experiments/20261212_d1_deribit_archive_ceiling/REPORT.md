# Couverture gratuite Deribit : plafond J+1 de 56,09 %, même avec deux jours

[Protocole](PROTOCOL.md) · [Code](check.py) · [Source de couverture](https://docs.tardis.dev/historical-data-details/deribit) · [Calendrier de l’API fichiers](https://docs.tardis.dev/downloadable-csv-files/api). Référence 54,521 % TWIN (1 826 jours). Attribution maximale : corriger toutes ses erreurs dans la fenêtre et garder toutes les décisions ailleurs.

| Origine autorisée | Jours appariés | Erreurs réparables | Plafond |
|---|---:|---:|---:|
| Onze fichiers réellement vérifiés, minuit après capture | 11 (0,60 %) | 5 | 54,775 % |
| Tous les premiers jours gratuits théoriques, minuit après capture | 33 (1,81 %) | 17 | 55,427 % |
| Idem, un jour de garde pour la publication du fichier | 33 (1,81 %) | 12 | 55,182 % |
| Les deux minuits après chaque date | 66 (3,61 %) | 29 | **56,089 %** |

Le premier minuit modélise ce qui serait connu avec réception historique du flux et non l'heure réelle de mise en ligne du CSV. Le deuxième minuit couvre la publication annoncée environ six heures plus tard. Ni le succès de collecte de 33 jours ni la stabilité au-delà de deux jours ne sont établis. Ce plafond exclut cette source libre et cette fenêtre comme correcteur unique à J+1 ; ne pas ajuster de modèle sur onze dates pour viser le seuil complet. Avec une couverture continue, un autre test serait nécessaire. Réserve fermée ; aucun ordre, score de modèle ou prix par cas.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_d1_deribit_archive_ceiling/check.py`.