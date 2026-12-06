# H1-91 · BRAIDLOOP (synthétique)

**Le jeton distingue la géométrie des boucles que les mesures de base confondent. Aucun test Bitcoin dans ce cycle.** Les deux trajectoires ont les mêmes retours comme multiensemble, le même net, la même plage, la même variation, la même somme de hauteurs, le même premier et dernier mouvement et les mêmes mesures grossières d’alternance. Le jeton voit deux fermetures imbriquées pour A, une pour B.

| Monde généré | Socle résumé | Socle + jeton de pile |
|---|---:|---:|
| La classe est liée à la structure par construction, bruit 15 % | 50,00 % aux cinq graines | 83,60 à 88,20 %, moyenne 86,12 % |
| Classe sans relation avec la structure | 50,00 % aux cinq graines | 45,60 à 52,40 %, moyenne 50,16 % |

1 500 paires d’entraînement et 500 paires évaluées par graine, cinq graines. Seuils de qualification atteints dans les deux mondes. Un modèle simple récupère la variable volontairement injectée; il ne prédit pas Bitcoin à 86 %. Les chemins sont propres et les amplitudes exactement appariables. Aucun bruit adversarial sur l’appariement ni test de généralisation BTC à ce stade. Le témoin nul à 45,60 % est une fluctuation sur un tirage, pas un effet directionnel à inverser.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_91_BRAIDLOOP.md) : `0d7f2c0999cae74f3ca3c0f2e2c5a49cd224a4e0`. Tests synthétiques : collision du socle, nombre de fermetures, réflexion et échelle, tests de suffixe et de préfixe. Deux exécutions CPU monothread : mêmes JSON octet pour octet. [Agrégats et empreintes](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.braidloop --out exotic91`.

**Suite** : préinscrire sur données BTC un alphabet ordinal grossier pour tolérer les amplitudes rarement égales. Comparer les fermetures imbriquées à la même grammaire qui apparie sans pile, à un mélange temporel des mêmes symboles et à CUT; conserver exactement la cohorte historique et laisser la réserve fermée.
