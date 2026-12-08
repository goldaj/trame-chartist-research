# D1-631 TRAININGLEDGER : aucune archive de prévisions de TRAIN retrouvée aux chemins canoniques

**457 archives quotidiennes contrôlées sur 630 numéros. Toutes commencent le 1er janvier 2017, finissent le 31 décembre 2021 et contiennent 1 826 dates.** 173 numéros sans archive au chemin standard, par exemple des audits sans fit ou formats différents. Aucun membre avec la paire explicite `t_train/pred_train` dans ces archives. Ce n'est pas une preuve d'absence dans tout le dépôt ou toutes les machines.

Pour tester honnêtement la sélection pénalisée d'un portefeuille, il faut produire des prévisions internes de TRAIN sans fuite, ou en recueillir prospectivement. Le catalogue des décisions de MONITOR reste utile pour identifier des alias, mais ne peut pas devenir TRAIN sans perdre son rôle d'évaluation. Aucun score calculé, ni prix, étiquette ou vecteur de prévisions chargé ; seules les dates et les noms de colonnes ont été inspectés.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/trainingledger_d1.py) · [Métriques](metrics.json). Deux exécutions identiques, 0,75 s et 0,33 s. Commande depuis le cache journalisé : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/trainingledger_d1.py OUT`. Réserve 2022–26 fermée.
