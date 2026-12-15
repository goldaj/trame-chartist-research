# Précision sur le calendrier

La mention « une heure avant la clôture cible » du rapport mélange deux instants. Le code forme d'abord l'origine `o=t−1 h`, où `t` est la clôture cible étiquetée, puis `token(o)` clôt le dernier bloc à `o−1 h=t−2 h`. Le résultat compare donc bien les mêmes origines avec une heure de retard du mot par rapport à l'origine. Métriques, témoins, cible et exécution inchangés.
