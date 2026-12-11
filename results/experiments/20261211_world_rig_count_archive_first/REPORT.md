# WORLD — Forage Baker Hughes : calendrier ordinaire, archive non qualifiée

La [FAQ Baker Hughes](https://rigcount.bakerhughes.com/rig-count-faqs) décrit le nombre d’appareils qui forent activement et le calendrier ordinaire : le vendredi à midi heure centrale américaine. En conversion saisonnière, cela correspond à 17 UTC en heure d’été et 18 UTC en heure d’hiver. Cette règle ordinaire ne certifie pas les exceptions ni l’heure effective d’une édition historique.

Le [catalogue](https://rigcount.bakerhughes.com/na-rig-count) liste une compilation nord-américaine jusqu’à 2016, datée du 6 avril 2017, et d’autres compilations plus récentes. Le lien du classeur borné à 2016 a répondu HTTP 403 lors de la récupération et n’a pas pu être inspecté. Deux relectures concordent sur ce constat. Le contenu, les dates de première disponibilité et les révisions restent inconnus ; ne pas rétrodater une compilation ni supposer que tous les vendredis étaient ordinaires. Ce signal d’activité de forage reste distinct des stocks EIA, mais aucun modèle n’a été ajusté.

Reproduction : `PYTHONPATH=. python research/trame_parallel/world_rig_count_archive_first.py --fetch`, puis sans réseau. Le champ `release_hours_in_archive=false` indique l’absence de vérification, pas l’absence d’horaires dans un fichier non lu.
