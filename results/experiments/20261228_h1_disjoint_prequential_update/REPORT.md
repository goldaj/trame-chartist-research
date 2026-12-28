# H+1 — retour de réponse sur les analogues disjoints

[Protocole](PROTOCOL.md) épinglé à 3aec9b19799d0f5a0c5aaf9efcefd0608e17e7c9. 16 SHA, 1 048 576 fixtures et sept décomptes de distinctions exacts, 768 tests de causalité sur étiquettes futures, 900 recomptages de cohortes exacts. 8 739 TRAIN, 1 443 + 1 443 DEV, réinitialisation au TRAIN avant chaque fenêtre séparée. 10/10 BA gelées et premières probabilités strictement reproduites dans les trois modes. Comparer les têtes à leur propre version gelée et LAST même mode, pas à CUT non apparié.

| Bras | Août–sept. BA % | Borne vs fixe pp | Nov.–déc. BA % | Borne vs fixe pp |
|---|---:|---:|---:|---:|
| LAST-FIXED | 55.099 | 0.000 | 56.902 | 0.000 |
| LAST-CUMUL | 55.099 | 0.000 | 56.902 | 0.000 |
| LAST-ROLL | 55.099 | 0.000 | 56.902 | 0.000 |
| MIN-FIXED | 55.145 | 0.000 | 56.687 | 0.000 |
| MIN-CUMUL | 55.145 | 0.000 | 56.687 | 0.000 |
| MIN-ROLL | 55.145 | 0.000 | 56.687 | 0.000 |
| REVERSE-MIN-FIXED | 54.785 | 0.000 | 56.769 | 0.000 |
| REVERSE-MIN-CUMUL | 54.970 | -0.047 | 56.699 | -0.211 |
| REVERSE-MIN-ROLL | 55.037 | -0.019 | 56.836 | -0.139 |
| CLOSE-FIXED | 55.099 | 0.000 | 56.902 | 0.000 |
| CLOSE-CUMUL | 55.099 | 0.000 | 56.902 | 0.000 |
| CLOSE-ROLL | 55.099 | 0.000 | 56.902 | 0.000 |
| SIGNED-FIXED | 55.099 | 0.000 | 56.902 | 0.000 |
| SIGNED-CUMUL | 55.099 | 0.000 | 56.902 | 0.000 |
| SIGNED-ROLL | 55.099 | 0.000 | 56.902 | 0.000 |

**Sur les deux fenêtres, LAST, MIN, CLOSE et SIGNED n'ont aucune décision changée par l'apprentissage en ligne.** REVERSE-MIN est seul sensible : le ROLL change 10 puis 3 décisions contre gelée (bornes −0,019/−0,139 pp), mais reste inférieur à LAST (55,037/56,836 vs55,099/56,902). Les changements de probabilités ne sont pas assimilés à des changements directionnels. Les effets anciens observés à J1 ne se transportent pas. 30 évaluations (10 replays et 20 nouvelles), réserve fermée, aucune sélection sur DEV déjà vus ni promotion. [Code](run.py) · [Agrégats](metrics.json), mêmes quatre répertoires natifs Bitstamp H1 ; aucune acquisition ni prix, poids ou résultat individuel diffusé.
