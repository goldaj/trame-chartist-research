# VALID · Cinq signes par token n’impliquent pas une reprise en cinq signes

18 états atteignables du parseur réduit, dont **17** différents d'un reset. Pour **les 17**, un suffixe favorable permet de retrouver le même état : au plus quatre signes si le suffixe le plus court est choisi. Mais pour **les 17**, il existe également un suffixe qui ne les réaligne jamais. Exemple : suite positive constante et reprise au milieu d'un token répétitif. Les deux lecteurs ferment tous les deux signes mais sur des parités opposées ; le graphe retrouve la même paire d'états distincts deux signes plus tard. Il n'existe donc aucune borne universelle de réchauffement, malgré le maximum de cinq signes par token.

Conséquence avant backtest : porter l'état et le préfixe complet depuis une origine commune, ou mesurer et déclarer la sensibilité à un second état d'initialisation. Ne pas traiter une durée arbitraire de warm-up comme une preuve de parité. Les 18 états réduits suffisent pour frontières/règle, pas pour reconstruire les valeurs du token si son contenu mémorise les signes antérieurs.

Deux redémarrages identiques, cycle vérifié et 88 paires distinctes atteignables. Aucun marché, cible ou score. [Protocole](PROTOCOL.md) · [Code](replay.cjs) · [Métriques](metrics.json).
