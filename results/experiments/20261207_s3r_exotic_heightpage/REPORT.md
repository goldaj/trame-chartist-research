# H1-377 HEIGHTPAGE — dix blocs autour de la hauteur 630000

[Protocole](../../../research/s3r_exotic/PROTOCOL_377_HEIGHTPAGE.md) · [Code](../../../research/token_grammar/heightpage_h1.py) · [Mesures](metrics.json)

[Esplora](https://github.com/Blockstream/esplora/blob/master/API.md) sert la page attendue : dix blocs, huit dans la bande comparée, liens valides, aucune heure rétrograde dans cette bande. Le bloc 630000 déclare le **11 mai 2020 à 19:23:43 UTC**, le sixième en comptant le bloc initial **20:47:38 UTC** ; l'exemple de cutoff serait **21:47:38 UTC**. Ce sont des horodatages déclarés, pas des heures de réception. La phase de subvention repart de zéro mais le champ de difficulté compact ne change pas entre 629999 et 630000 ; ne pas assimiler les deux événements.

Une page ne suffit pas à construire la hauteur quotidienne éligible sur 2017–21. Prochain pas : ancre indépendante au début du corpus et contrôle des agrégats de cadence aux repères datés, avant toute jointure. Aucun prix, fit, ordre ni réserve ; une requête et deux relectures identiques.
