# WORLD — Calendrier d’archives WPSR 2016

L’[index officiel général](https://www.eia.gov/petroleum/supply/weekly/archive/index.php) contient **52 liens datés pour 2016**, dédupliqués et relus deux fois à l’identique. Les alias annuels ne sont pas exploitables (403/404), mais l’index général suffit pour le calendrier. Les trois dates contrôlées directement au cycle précédent y figurent ; il liste aussi le 7 décembre, dont le document individuel n’a pas encore été récupéré.

**45 mercredis et sept jeudis** ; 38 intervalles de sept jours, six de six et sept de huit. L’impression d’un mercredi constant déplacerait sept éditions d’une journée. Ce comptage ne prouve ni l’heure exacte, ni le contenu ou la semaine observée des éditions non vérifiées. Étape suivante : vérifier les tables originales par petits blocs chronologiques, commencer avec les semaines qui contiennent l’une de ces exceptions, puis étendre TRAIN sans date de publication imputée. Aucun ajustement BTC.

Reproduction : `PYTHONPATH=. python research/trame_parallel/world_wpsr_calendar_2016.py --fetch` puis sans option. Empreinte de l’index et 52 dates dans les métriques.
