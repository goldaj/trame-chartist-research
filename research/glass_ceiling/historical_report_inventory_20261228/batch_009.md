# Relecture étendue 009 — rangs 161–180

Snapshot `2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4`. 20 rapports historiques intégralement lus, blobs conformes. MINUTE/MOSAIC/PHASE protocoles épinglés vérifiés pour la cohorte commune ORBIT/DR8. Aucun résultat de marché ancien reproduit, ni acquisition de données, ni réserve.

- 161. [20261206_s3r_exotic_markbase](../../../results/experiments/20261206_s3r_exotic_markbase/REPORT.md) : Écart terminal et signe opposé sans fit ; l'ajout ne reproduit pas l'effet CUT, témoin antérieur et base appariés.
- 162. [20261206_s3r_exotic_minute](../../../results/experiments/20261206_s3r_exotic_minute/REPORT.md) : M1 fermé aligné sur H1, masque neutre sans retirer les cas ; pas de gain attribué à l'ordre des bandes versus tri, information additionnelle ≠ iso-information.
- 163. [20261206_s3r_exotic_mirror](../../../results/experiments/20261206_s3r_exotic_mirror/REPORT.md) : Valeurs signées et énergie : contraste face à énergie seule, mais tri des blocs conserve l'essentiel ; pas de gain attribué au temps.
- 164. [20261206_s3r_exotic_mooring](../../../results/experiments/20261206_s3r_exotic_mooring/REPORT.md) : Niveau médian gelé avant phase, durée et traversées, histogramme gardé avec inversion partielle ; pas de gain.
- 165. [20261206_s3r_exotic_mosaic](../../../results/experiments/20261206_s3r_exotic_mosaic/REPORT.md) : Dictionnaire ternaire profond : cases nominales très supérieures aux occupées, contextes rares, repli parent ; profondeur dégrade Brier et direction.
- 166. [20261206_s3r_exotic_noiseweight](../../../results/experiments/20261206_s3r_exotic_noiseweight/REPORT.md) : Pondération par volatilité passée, rotation au sein du mois et mêmes cas de score ; aucune valeur attribuée à choisir les calmes.
- 167. [20261206_s3r_exotic_occupancy](../../../results/experiments/20261206_s3r_exotic_occupancy/REPORT.md) : Fractions des quartiles extérieurs se compensent mécaniquement hors ex æquo ; durées de séjour portent l'ordre, sans gain robuste.
- 168. [20261206_s3r_exotic_oddsindex](../../../results/experiments/20261206_s3r_exotic_oddsindex/REPORT.md) : Dynamique de convictions déjà émises distincte de l'erreur résolue ; retard 24h et conviction présente, mêmes cas et seuil.
- 169. [20261206_s3r_exotic_openword](../../../results/experiments/20261206_s3r_exotic_openword/REPORT.md) : Pile ouverte et filet de contrôle, net préservé ; âge signé frugal proche mais pas gain.
- 170. [20261206_s3r_exotic_orbit](../../../results/experiments/20261206_s3r_exotic_orbit/REPORT.md) : ORBIT compact : colonnes répétées changent pénalité Ridge effective ; inversion modifie dernier point, n'est pas nul statistique. Frugal sélection exploratoire.
- 171. [20261206_s3r_exotic_oriel](../../../results/experiments/20261206_s3r_exotic_oriel/REPORT.md) : Classes signe×amplitude relative TRAIN, témoin bit de hachage factice et somme des probabilités ; aucun gain sur binaire.
- 172. [20261206_s3r_exotic_packet](../../../results/experiments/20261206_s3r_exotic_packet/REPORT.md) : Différences dyadiques normalisées par variation, Haar et témoin permutation ; pas de gain sur énergie ou CUT.
- 173. [20261206_s3r_exotic_palisade](../../../results/experiments/20261206_s3r_exotic_palisade/REPORT.md) : Ordre franchissement/réentrée de bandes antérieures distinct dans fixture, pas de signal directionnel, Brier descriptif.
- 174. [20261206_s3r_exotic_parity](../../../results/experiments/20261206_s3r_exotic_parity/REPORT.md) : Produits de signes antisymétriques : changement sous inversion temporelle n'est pas preuve de signal ; témoin décalage et permutation marges.
- 175. [20261206_s3r_exotic_pav](../../../results/experiments/20261206_s3r_exotic_pav/REPORT.md) : Projection isotone améliore reconstruction par souplesse mécanique, change peu orientation préférée et perd en direction.
- 176. [20261206_s3r_exotic_pebble](../../../results/experiments/20261206_s3r_exotic_pebble/REPORT.md) : Discrétisation TRAIN quantiles vs uniforme et continu ; non-infériorité non atteinte, cardinalité effective à mesurer.
- 177. [20261206_s3r_exotic_persist](../../../results/experiments/20261206_s3r_exotic_persist/REPORT.md) : Persistance avec âges de fusion : améliore persistance seule, pas le socle ORBIT ; structure synthétique distincte de transport.
- 178. [20261206_s3r_exotic_phase](../../../results/experiments/20261206_s3r_exotic_phase/REPORT.md) : Phase FFT contre énergie et translation circulaire à modules constants, contrôle à largeur mais degrés de liberté différents ; phase nuisible.
- 179. [20261206_s3r_exotic_pivot](../../../results/experiments/20261206_s3r_exotic_pivot/REPORT.md) : Choix segment actif bat calme/ancien mais pas segment récent ni totalité ; origine du gain probablement rang terminal, pas activité démontrée.
- 180. [20261206_s3r_exotic_polar](../../../results/experiments/20261206_s3r_exotic_polar/REPORT.md) : Orientation de géométrie par tendance passée, comparateurs additifs et polarité ancienne, pas de gain attribué.

## Patterns utiles

- ORBIT documentait déjà que la duplication change la pénalisation effective, tandis que MOSAIC reliait profondeur nominale, occupation et repli. OCCUPANCY contient une redondance exact hors égalités ; ce sont des antécédents des certificats de support récents.
- PIVOT montre pourquoi une piste peut sembler positive face à un témoin faible (calme ou ancien) mais perdre face à récent ou totalité : toujours inclure le contrôle fort frugal.
- NOISEWEIGHT et ODDSINDEX séparent poids TRAIN et état disponible à l'inférence. ORIEL, PAV et PERSIST distinguent supervision auxiliaire, reconstruction du passé et prévision. PHASE/MIRROR/PARITY isolent les invariances sans transformer une fixture réussie en gain de marché.
