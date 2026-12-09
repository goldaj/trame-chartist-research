# D1-738 · ANTIPHON — le même mot, avec un trajet inverse

Pour fermer une clause, on demande deux triplets non chevauchants qui ont exactement les mêmes directions horaires mais trois bits de trajet opposés. Le bit est haut si le parcours minute fait plus de deux fois le déplacement net horaire. L'écho de direction seul ferme sur tous les jours ; l'écho avec bits opposés **ne ferme sur aucun des 1 826 jours MONITOR**. Le bit est haut dans **99,80 %** des heures de ces fenêtres. Le TRAIN long contient 43 fermetures, toutes antérieures à la période de TRAIN court. Une règle peut donc devenir complètement muette en changeant d'époque.

| Même MONITOR, 1 826 jours | Clauses closes | Direction J+1 équilibrée, TRAIN long |
|---|---:|---:|
| TWIN | — | 54,521 % |
| Trajets minute complémentaires | 0 | 54,173 % |
| Signes répétés, sans condition sur le trajet | 1 826 | 53,834 % |
| Plage H1 à la place du trajet minute | 1 526 | 53,139 % |
| Bits minute de la veille | 1 | 54,113 % |

Le modèle global change quand même **35 décisions** sur 1 826 pour le bras principal, alors que toutes les clauses sont ouvertes. Le changement vient de la correction du décodeur sur le vecteur nul après son ajustement sur un TRAIN où quelques clauses ferment, **pas** de motifs minute observés en MONITOR. En TRAIN court, aucune fermeture non plus et le bras reproduit TWIN. Écart long vs TWIN : **−0,348 point**, IC [−0,944 ; +0,247]. On écarte le bras minute sur cette règle gelée ; un futur réglage devrait qualifier ce bit sur des périodes d’entraînement distinctes avant de tester.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/antiphon_d1_738.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. La moyenne de fermeture est manquante (pas zéro) lorsqu’aucune clause ne ferme ; le contrôle de sérialisation n’a changé aucune prédiction. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/antiphon_d1_738.py d1_738/c`. Or prévu sur support apparié, réserve fermée, aucun ordre.
