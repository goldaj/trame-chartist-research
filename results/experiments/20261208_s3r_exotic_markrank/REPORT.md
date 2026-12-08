# H1-542 MARKRANK

Décrire le niveau terminal à origine−2 min relativement aux cinq précédents, sans changer l'ancre utilisée dans la cible historique. La marque sort de l'enveloppe sur 17 950 fenêtres ajustées (41,69 %). Le signe du rang diffère du témoin retardé dans 22 897 fenêtres (53,18 %). Les champs de marque changent 456 décisions face aux marges.

BA : **55,625 %** pour la marque récente, 55,705 % pour la marque retardée, 55,608 % pour la marque intérieure, 55,605 % pour les marges, 55,714 % CUT. Écart vs CUT −0,090 point, IC95 apparié mois [−0,244 ; +0,072]. Contre marque retardée −0,081 [−0,193 ; +0,022] ; Brier 0,245565, contre 0,245557 retardé. Le rang et le dépassement existent comme description de l'entrée, mais ne permettent pas de conclure à un apport directionnel. Aucune clôture de la cible ni cotation de l'origine ne sont utilisées pour les nouveaux champs.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/markrank_h1.py). Plis mensuels, seuil et repli CUT conservés. Deux exécutions identiques, métriques et prédictions privées. Réserve 2022–26 fermée, aucun ordre.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/markrank_h1.py exotic542/a` ; répéter avec `exotic542/b`.
