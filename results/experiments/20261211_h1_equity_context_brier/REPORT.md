# H+1 · Les probabilités de la table actions sont moins bonnes aussi

Les directions étaient [identiques à CUT](../20261211_h1_equity_context_gate/REPORT.md). Sur les mêmes **17 395 heures**, évaluer les probabilités lissées bat-il CUT ? **Non** : erreur de Brier (plus bas = meilleur) **0,245403** pour S&P + NVIDIA contre **0,244907** CUT, **0,245260** pour la table CUT seule et **0,245233** avec S&P seul. Le bras retardé donne **0,245459**.

Le contexte complet donne **+0,000496 d’erreur** contre CUT, intervalle descriptif apparié **[+0,000163 ; +0,000827]** en rééchantillonnant les **757 séances** et toutes les heures qui leur sont rattachées. Il est sous CUT chacune des trois années. S&P seul fait un peu mieux que la table sans S&P mais ne dépasse toujours pas CUT. Le contexte complet n’est pas clairement meilleur que son propre témoin retardé (intervalle traverse zéro).

Aucun changement des cellules, aucun réglage après lecture, deux exécutions identiques, inversion de la vérité MONITOR sans effet sur les sorties. Ces probabilités n’améliorent ni la décision ni le Brier dans ce test. [Protocole](PROTOCOL.md) · [Code](audit.py) · [Agrégats](metrics.json).
