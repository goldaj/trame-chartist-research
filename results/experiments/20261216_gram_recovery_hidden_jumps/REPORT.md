# GRAM · Les sauts hors catalogue invalident des coupures apparemment certaines

L’arbre d’observation certifie les **729/729** chemins étroits de six pas. En autorisant des sauts de deux unités, sur **15 625 chemins**, seules **3 780** trajectoires passent tous les contrôles de support du modèle étroit. Même parmi celles-ci, il émet **802 faux certificats (21,22 %)** : 215 dates fausses, 587 absences de coupure erronées. Le même OHLC et les deux mêmes réponses ne suffisent donc pas à valider l’hypothèse sur les sauts.

À lectures inchangées, laisser toutes les trajectoires élargies compatibles dans le calcul fait tomber les certificats à **287**, tous corrects et tous des absences de coupure. On perd les 309 vraies coupures que le modèle étroit trouvait, mais dont la certitude dépendait de sa restriction. Les 3 493 autres certificats sont retirés. Ce résultat porte sur cet arbre, pas sur l’optimum qu’un arbre réentraîné sur le catalogue élargi pourrait atteindre.

**Suite :** pour transposer en marché, rendre explicite l’hypothèse sur l’amplitude des pas ou émettre un token « coupure inconnue ». Un témoin qui tolère seulement un saut atypique permettrait de mesurer le coût d’une hypothèse moins forte. Pas de score de marché. [Protocole](PROTOCOL.md) · [Code](check.js) · [Comptes](results.json), réexécution : `node check.js`.
