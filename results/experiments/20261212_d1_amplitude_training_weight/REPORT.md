# J+1 — Surpondérer les grands mouvements passés détériore la direction

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). 1 826 clôtures cibles BTC/USD Bitstamp 2017–21 ; mêmes 14 entrées, même seuil et même cible que TWIN. La pondération ne touche qu'aux mouvements déjà résolus dans TRAIN. Aucun choix selon l'amplitude future.

| Poids d'apprentissage | BA | Δ TWIN (IC95 % mensuel apparié) | Brier | Réparées / ajoutées |
|---|---:|---:|---:|---:|
| Uniformes (TWIN) | 54,521 % | — | 0,247736 | — |
| ×2 si amplitude ≥1 % | **52,698 %** | −1,822 [−3,124 ; −0,485] pts | 0,248138 | 59 / 93 |
| ×2 si amplitude <1 % | 53,571 % | −0,949 [−2,962 ; +0,958] pt | 0,247542 | 118 / 135 |
| Poids ≥1 % permutés par rotation intra-classe | 53,300 % | −1,220 [−2,293 ; −0,082] pts | 0,247923 | 45 / 66 |

Primaire vs rotation : −0,602 pt [−1,910 ; +0,667]. Le rappel baisse dans les deux classes (non-hausses : 58,48→57,18 %, hausses : 50,56→48,22 %), et le primaire perd tous les cinq plis : 54,585 / 48,574 / 49,575 / 56,092 / 52,435 %, contre 55,507 / 49,917 / 52,500 / 56,652 / 55,698 %. Le bras petites amplitudes a un Brier brut inférieur, mais pas de gain de direction. Rien n'est retenu. Que les grands mouvements expliquent une partie du score de TWIN après coup ne veut pas dire que donner deux fois plus de poids à leurs labels améliore la direction hors pli ; cette pondération ne tranche pas toutes les pertes possibles.

Rejeu : enregistrer le [module de référence](https://github.com/goldaj/trame-chartist-research/blob/main/results/experiments/20261212_valid_twin_reference_replay/check.py) en `twin_input.py` près du script, exécuter `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py` depuis la racine des entrées gelées. Parité poids uniformes (10⁻¹⁴), masse unitaire par classe, empreinte des bougies pré‑2022 et cohortes contrôlées. Ni réserve, ni donnée individuelle publiée.