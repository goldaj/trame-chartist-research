# H1-827 · ERAWEIGHT — peut-on conserver les années anciennes sans surpondérer leurs heures atypiques ?

Même coupe et mêmes cinq champs que GAPRETURN, mêmes 43 800 origines. Dans les clauses d’entraînement closes, **69,08 %** des heures 2013–14 tombent dans le tiers le plus volatil défini par 2015–16, contre 33,33 % des heures récentes par construction. On réduit le poids d’anciennes heures trop fréquentes en croisant amplitude et part des minutes avec échange. Cette opération est ajustée uniquement dans TRAIN. Sur 15 008 anciens cas, il reste une masse de poids équivalente à **9 645**, soit **64,26 %**. Le témoin uniforme applique exactement la même masse ancienne, sans cibler de cellules.

| Même MONITOR | Direction H+1 équilibrée |
|---|---:|
| CUT | 55,714 % |
| TRAIN récent seulement | 55,721 % |
| TRAIN long uniforme à poids unitaires | 55,676 % |
| TRAIN long, réduction uniforme des heures anciennes | 55,700 % |
| TRAIN long, amplitude seule | 55,692 % |
| TRAIN long, amplitude × présence d’échanges | 55,697 % |

La comparaison principale à masse égale donne **−0,002 point** contre la réduction uniforme (IC mensuel [−0,014 ; +0,009]). La baisse de poids récupère nominalement une partie de l’écart du TRAIN long, mais aucun bénéfice propre du ciblage par régime n’est établi. La pondération ne change ni les tokens ni l’application sur les clauses ouvertes (CUT intact). Aucun bras n’établit une amélioration de CUT.

[Protocole avant exécution](PROTOCOL.md), [code](../../../research/token_grammar/eraweight_h1_827.py), [agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées ; vérification numérique du Ridge à poids unitaires. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/eraweight_h1_827.py exotic827/a`. Pas d'ordre, pas d'accès à la réserve 2022–26, pas de nouveau mécanisme de segmentation.
