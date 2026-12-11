# H1-1277 · Horloge asynchrone unique

**55,736 %** contre **55,714 %** CUT, écart +0,022 point (IC95 % par mois [−0,063 ; +0,107]). La durée seule et le témoin sans exigence d’unicité ont le même score. Recommandation du signe suivant masquée : 55,734 %. Asynchronisme réciproque 55,692 %, quatre clés obligatoires 55,717 %, histogramme 55,720 %. La variante limitée aux fermetures obtient 55,706 %, sous CUT. Aucun gain établi.

4 244 fermetures (9,69 % des 43 800 origines), 2 471 / 1 255 / 518 à 6/7/8 lettres ; TRAIN long 2 959. Court 55,638 %, étendu 55,371 %. Le test synthétique de prédiction du prochain signe littéral, à 50 % sur les cas couverts, ne porte pas sur le score BTC ; aucun score littéral de marché revendiqué.

Fixture Python exhaustive, deux sorties identiques : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/async_context_unique_h1_1277.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/async_context_unique_h1_1277.py). Pas de changement de repère ni accès à la réserve.
