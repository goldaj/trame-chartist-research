# Audit de perte probabiliste H+1 : décisions alias mais probabilités distinctes

[Protocole](PROTOCOL.md) gelé au commit bd57ba23d16d4f959df0f6302f8d92256e811134, [audit](audit.py), [agrégats](summary.json). Aucun nouveau classifieur ni ajustement de seuil ; 20 scores BA reproduits exactement (20/20) sur deux fenêtres, diagnostics de Brier/logloss équilibrés. **Tous les six bras du lot terminal modifient la probabilité sur 1335/1335 origines dans chaque fenêtre en gardant la même décision que LAST.** Malgré ces différences, aucun des douze scores n'a de borne de gain positive sur Brier ni logloss contre LAST ou COUNT. Ce n'est pas simplement un effet d'un seuil de 0,5 masquant un gain robuste dans les probabilités.

- SLOPE : déplacement moyen absolu 3,479 puis 3,512 points de probabilité contre LAST ; Brier gain +0,385 puis −0,171 ×10⁻³, bornes −1,501/−1,745 ; contre rotation +0,681/+0,723 mais bornes −0,558/−0,317. Le même biais est retrouvé en logloss. Aucun gain transporté.
- REL : dégradation contre les deux témoins et rotation dans les deux fenêtres. EXCESS : Brier −1,226 puis +0,064 ×10⁻³ contre LAST, borne −1,826 puis −0,583. La rotation EXCESS est seule à gagner robustement contre sa version réelle en août–septembre (+1,655, borne +0,696 ; logloss borne +1,420) ; cet avantage ne se transporte pas.
- Les trois variantes réelles restent dans la même orientation que CAL indépendante pour les 2 670 occurrences chacune, malgré probabilités modifiées. Ce diagnostic ne dit pas que l'amplitude des vraisemblances est stable. Comparer les pertes plutôt que multiplier les seuils ; aucune raison de retuner cet alphabet sur ces dates déjà exposées.

Valeurs de pertes et gains multipliées par mille pour la lisibilité ; plus petit est mieux pour les pertes, positif est mieux pour le gain. Brier et logloss équilibrés par classe. « CAL diff. » = nombre d'orientations qui diffèrent entre modèles TRAIN et CAL, sur cellules doublement supportées.

| Fenêtre | Bras | Brier ×1000 | Logloss ×1000 | Probabilités changées | Brier vs LAST gain / borne | Brier vs COUNT borne | Brier vs rotation borne | Logloss vs LAST borne | CAL diff. |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Août–sept. | LAST | 247,761 | 688,667 | 0 | 0,000 / 0,000 | -1,971 | — | 0,000 | 0 |
| Août–sept. | COUNT8 | 246,689 | 686,584 | 1335 | 1,073 / 0,253 | 0,000 | — | 0,399 | 23 |
| Août–sept. | SIGNED | 247,945 | 689,051 | 1335 | -0,184 / -0,972 | -2,414 | — | -1,992 | 0 |
| Août–sept. | ABS | 248,182 | 689,532 | 1335 | -0,421 / -1,114 | -2,486 | — | -2,279 | 0 |
| Août–sept. | RUN-REL | 248,242 | 689,656 | 1335 | -0,481 / -1,320 | -2,811 | -2,360 | -2,686 | 0 |
| Août–sept. | RUN-REL-ROT | 247,375 | 687,908 | 1335 | 0,386 / -0,761 | -2,191 | -0,599 | -1,617 | 0 |
| Août–sept. | RUN-SLOPE | 247,376 | 687,914 | 1335 | 0,385 / -1,501 | -2,740 | -0,558 | -3,119 | 0 |
| Août–sept. | RUN-SLOPE-ROT | 248,057 | 689,341 | 1335 | -0,296 / -2,185 | -3,357 | -1,904 | -4,593 | 0 |
| Août–sept. | RUN-EXCESS | 248,987 | 691,167 | 1335 | -1,226 / -1,826 | -3,379 | -2,613 | -3,714 | 0 |
| Août–sept. | RUN-EXCESS-ROT | 247,332 | 687,797 | 1335 | 0,429 / -0,249 | -1,781 | 0,696 | -0,514 | 22 |
| Nov.–déc. | LAST | 245,106 | 683,327 | 0 | 0,000 / 0,000 | -1,042 | — | 0,000 | 0 |
| Nov.–déc. | COUNT8 | 244,902 | 682,961 | 1335 | 0,204 / -0,625 | 0,000 | — | -1,385 | 22 |
| Nov.–déc. | SIGNED | 244,743 | 682,585 | 1335 | 0,363 / -0,376 | -0,777 | — | -0,762 | 0 |
| Nov.–déc. | ABS | 245,557 | 684,232 | 1335 | -0,451 / -1,168 | -1,712 | — | -2,366 | 0 |
| Nov.–déc. | RUN-REL | 245,956 | 685,050 | 1335 | -0,850 / -1,699 | -2,107 | -2,017 | -3,457 | 0 |
| Nov.–déc. | RUN-REL-ROT | 245,203 | 683,506 | 1335 | -0,097 / -1,003 | -1,686 | -0,513 | -2,054 | 0 |
| Nov.–déc. | RUN-SLOPE | 245,277 | 683,688 | 1335 | -0,171 / -1,745 | -2,117 | -0,317 | -3,586 | 0 |
| Nov.–déc. | RUN-SLOPE-ROT | 246,000 | 685,245 | 1335 | -0,894 / -2,648 | -2,890 | -1,746 | -5,617 | 0 |
| Nov.–déc. | RUN-EXCESS | 245,041 | 683,189 | 1335 | 0,064 / -0,583 | -1,200 | -0,617 | -1,189 | 0 |
| Nov.–déc. | RUN-EXCESS-ROT | 245,464 | 684,046 | 1335 | -0,358 / -1,082 | -1,637 | -1,476 | -2,184 | 26 |

Python 3.12.16/NumPy 2.3.5 ; 16 SHA archives vérifiés par le [parent](../../../results/experiments/20261231_h1_terminal_run_volume/run.py). `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python audit.py ../../../results/experiments/20261231_h1_terminal_run_volume/run.py ROOT_S1 ROOT_T3 ROOT_T4 ROOT_2019`. 364 préfixes, deux reprises 2,032 et 1,752 secondes, sorties identiques SHA256 a302fb4851ce04d38606e66651fb7a4e16057473aa7e295232f2358de571129c. Aucun nouveau backtest BA, 20 rejeux diagnostiques (pas 20 nouvelles stratégies) sur corpus historique réutilisé. Réserve fermée.
