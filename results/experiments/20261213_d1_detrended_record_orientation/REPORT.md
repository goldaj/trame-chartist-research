# J+1 · L’ordre du haut et du bas après retrait de la pente

Sur **731 jours appariés**, **54,264 % contre 56,317 % TWIN**, écart **−2,053 points**, IC apparié mensuel [−4,643 ; +0,404]. La forme change 76 décisions : **31 corrections, 45 dommages**. Le score du candidat est **57,192 %** contre 56,652 % en 2020, puis **51,017 %** contre 55,698 % en 2021. Pas de transfert du petit avantage initial.

| Bras sur tous les jours | BA |
|---|---:|
| TWIN | 56,317 % |
| Ordre max/min après retrait de la pente, pondéré | 54,264 % |
| Ordre max/min avant retrait de la pente, même amplitude | 55,493 % |
| Rendement terminal rapporté à la variation totale | 56,066 % |
| Amplitude résiduelle sans orientation | 50,696 % |

L'écart favorable contre l'amplitude seule n'est pas une victoire contre les témoins plus informatifs. L'amplitude (non signée) sert ici de biais variable vers la hausse et change 256 décisions, dont 137 dommages, malgré un meilleur Brier relatif au seuil. Ce score ne démontre aucun gain de direction. Dans le JSON, `cut` est le nom générique hérité du comparateur (ici TWIN ou le témoin explicite du contraste direct).

25 clôtures nécessaires, dont celle immédiatement avant la journée étudiée ; aucune heure suivante dans le token. Vérification du sens sur les vraies clôtures de la cible et de l'origine pour 1 826 dates, précontrôle UTC sur trois cas, empreintes testées et deux exécutions identiques. Aucun événement intrabougie reconstruit, aucun label 2022–26 ouvert. Commande : `OPENBLAS_NUM_THREADS=1 python run.py historique_horaire.csv.gz archive_twin.npz` (NumPy). [Protocole](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json).