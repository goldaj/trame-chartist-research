# Diagnostic chronologique · Le témoin à deux signes
27 décembre 2026. **Le score 57,36 % provient du témoin à un seul signe en 2020/21 ; il ne se transporte pas aux autres périodes.** Diagnostic post-hoc d'une observation connue, pas de validation confirmatoire. [Protocole avant ce calcul](https://github.com/goldaj/trame-chartist-research/blob/34006c8a23656aa077af457dec6b054dc32c5866/results/experiments/20261227_meta_d1_two_sign_transport/PROTOCOL.md), [runner](run.mjs), [agrégats détaillés](metrics.json).

Source identique au pilote D1, 2012–21, blob a8f2da91cb00fce75117ba5bf000384f240abd56, empreinte FNV-1a 64 8bc16902c74ab2e0. Deux exécutions identiques V8 ; contrôle futur PASS, reproduction exacte du score BASE des relations d'intervalles. Wrapper Node non exécuté séparément. 4 fenêtres × 4 bras (16 ajustements, seulement quatre règles). TRAIN cumulatif avant chaque fenêtre, cibles communes.

| Période | TRAIN | Test | ONE BA % | PAIR BA % | BAG BA % | LAG BA % | Δ PAIR vs ONE pts | Borne basse pts |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2016 | 1091 | 731 | 45.672 | 46.019 | 46.019 | 48.154 | 0.347 | -2.468 |
| 2017–2018 | 1822 | 730 | 50.651 | 50.651 | 52.082 | 48.770 | 0.000 | 0.000 |
| 2019–2019 | 2552 | 365 | 51.005 | 48.317 | 48.317 | 51.325 | -2.688 | -6.053 |
| 2020–2021 | 2917 | 731 | 57.362 | 57.362 | 53.143 | 49.642 | 0.000 | 0.000 |

En 2020/21, PAIR et ONE ne changent **aucune** décision. Ils dépassent BAG de 4,219 points (borne descriptive +0,694), mais cet avantage n'existe pas dans les trois autres fenêtres. Le complément de contexte n'explique donc pas le 57,36 % : effet de régime/choix de règle simple sur période explorée. Une période de gains ne permet ni 60 % confirmé ni score supérieur à TWIN apparié. Conserver ONE comme contrôle frugal sur cohortes locales, sans ajuster d'horizon ni paramètre sur la période 2020/21. Ne pas retuner les quatre bras. Le prochain essai doit porter sur une autre source/une représentation réellement distincte.

Reproduction : `node run.mjs pre2022.csv` (lignes 1–3654 LF final). Aucun accès réserve, aucun cours brut ni prédiction par cas publié.
