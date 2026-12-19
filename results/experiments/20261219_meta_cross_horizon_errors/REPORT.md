# Les erreurs horaires déjà réglées n’aident pas TWIN à J+1
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 1 086 jours TRAIN, 727 jours de monitoring historiques identiques pour tous les bras ; quatre dates exclues pour fenêtre horaire fraîche ou décalée incomplète. Les labels quotidiens natifs étaient exactement appariés. La dernière clôture H+1 utilisée précède l'origine J+1 d'au moins une heure, pas une preuve de reçu intrajournalier en conditions réelles.

| Règle | Exactitude équilibrée sur les mêmes 727 jours |
|---|---:|
| TWIN | 56,35 % |
| Marge TWIN + proportions H+1 (réalisé et prévu) | 52,30 % |
| Ajout du taux d’erreur H+1 frais | 51,04 % |
| Ajout du même taux retardé d’une semaine | 50,36 % |

L'erreur fraîche fait moins bien que le contenu seul (−1,26 point, borne −2,53 points), et son +0,68 point vs retard n'est pas établi (borne −1,04). Pas de soutien pour réutiliser ainsi les erreurs de l'autre horizon et pas d'imputation. Les références générales restent à 56,32 % sur 731 jours ; ne pas assimiler le score apparié 56,35 % à une amélioration. Aucun accès réserve. Double rejeu identique : `833ef5b0b556ea2158a80f004df63c8385eeccd4c172d46aac997acf91aa7e94`. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py CUT.npz TWIN.npz BTC_2017_19 BTC_2020_21`.