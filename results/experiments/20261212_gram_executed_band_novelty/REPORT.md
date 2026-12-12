# Volume exécuté : le premier passage et la revisite ne sont pas dans l’histogramme

[Protocole avant analyse](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Agrégats](metrics.json). 5 184 séquences synthétiques et 31 104 préfixes vérifiés. Les groupes conservent ouverture, clôture, extrêmes et **même multiensemble des tailles dans chaque bande de prix**, donc aussi volume par bande. Dans **184 groupes sur 266 (69,2 %)**, le volume en première rencontre varie malgré ces marges identiques ; dans 99 groupes, la version signée varie.

**Collision.** Pour la suite de niveaux `0,-1,-1,-1,-1,0`, produire `1,2,1,1,1,1` ou `1,1,2,1,1,1` conserve le profil. Le volume dépensé aux premières rencontres est 3 ou 2 sur 7 selon l’ordre. Le marqueur d’événement est déjà décidé à chaque préfixe ; le ratio est calculé avec le volume disponible à ce préfixe, pas à l’aide du futur.

**Pilote envisagé après qualification de la source.** Bloc de trades clôturé, bandes log-prix définies à l’avance, comparer profil de volume / partition première rencontre–revisite / mélange après réordonnancement des tailles **dans chaque bande**. Utiliser un témoin qui conserve aussi le nombre de touches ; traiter les égalités d’horloge par paquets. Si la réception et les timestamps ne distinguent pas l’ordre causal, utiliser un état ambigu plutôt qu’un ordre inventé. Aucun score BTC ni ouverture de réserve.
