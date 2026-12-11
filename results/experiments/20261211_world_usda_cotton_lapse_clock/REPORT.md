# WORLD — Deux horloges USDA durant l’arrêt de 2018–19

Le [Cotton Market Review du 31 janvier 2019](https://esmis.nal.usda.gov/sites/default/release-files/w9505044z/fq9781478/cv43p333j/CNWWCMR.PDF#page=6) marque explicitement quatre cellules du prix mondial ajusté comme « Shutdown / 0.00 ». Ces cellules sont **manquantes**, pas un prix nul. Il signale aussi que les ventes hebdomadaires complètes de la FAS n’avaient pas été publiées depuis le 20 décembre, alors que le canal quotidien redémarrait. Ce sont deux séries séparées.

Le [numéro du 22 février](https://esmis.nal.usda.gov/sites/default/release-files/w9505044z/pg15bm73d/k930c406w/CNWWCMR.PDF#page=6) consolide six semaines, événements âgés de **8 à 43 jours** à la date du numéro. Cette date qualifie le bulletin consolidé AMS, **pas** la minute de première diffusion de chaque rapport FAS. Exemple indépendant : le [calendrier NASS du 30 janvier](https://esmis.nal.usda.gov/sites/default/release-files/h989r321c/8s45qf94j/pg15bm13z/01-30-19_Report_Reschedule_ASB_Notice_Final.pdf#page=1) prévoit une publication combinée des prix d’arachide le 8 février à **20 h UTC** (heure prévue, édition exacte à confirmer). Aucun de ces rattrapages ne doit générer six annonces indépendantes à leurs dates d’observation.

Pour le token monde : coder `publication_absente`, `nombre_de_semaines_dans_la_diffusion` et dates d’observation, et vérifier les éditions originales avant tout entraînement. Pas de test BTC ici.

[Métriques calendaires](METRICS.json).
