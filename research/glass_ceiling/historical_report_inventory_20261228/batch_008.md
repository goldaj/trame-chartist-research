# Relecture étendue 008 — rangs 141–160

Snapshot `2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4`. 20 rapports historiques intégralement lus, blobs conformes. Aucune nouvelle mesure, ni réutilisation de prix, de scores historiques non requalifiés ou de réserve.

- 141. [20261206_s3r_exotic_gap](../../../results/experiments/20261206_s3r_exotic_gap/REPORT.md) : Ouvertures horaires permutées/réfléchies en gardant clôtures et bornes ; ouvertures contrefactuelles, pas cotations observées, aucune attribution.
- 142. [20261206_s3r_exotic_gate](../../../results/experiments/20261206_s3r_exotic_gate/REPORT.md) : Régime volatilité et interactions : mêmes champs sans produit ou régime retardé ; interactions n'ajoutent pas de preuve.
- 143. [20261206_s3r_exotic_glass](../../../results/experiments/20261206_s3r_exotic_glass/REPORT.md) : CAIRN Brier légèrement meilleur de façon rétrospective, direction non ; correction par mois/trimestre et comparateurs multiples, pas test indépendant.
- 144. [20261206_s3r_exotic_harmonic](../../../results/experiments/20261206_s3r_exotic_harmonic/REPORT.md) : Courbures couplées de deux heures : forme additive et rotation à marges conservées ne sont pas dépassées.
- 145. [20261206_s3r_exotic_hinge](../../../results/experiments/20261206_s3r_exotic_hinge/REPORT.md) : Décomposition ouverture/corps à la minute, redistribution des sauts et compensation du corps gardant trajectoire close exacte : antécédent direct des tests gap/body, pas de gain.
- 146. [20261206_s3r_exotic_hull](../../../results/experiments/20261206_s3r_exotic_hull/REPORT.md) : Enveloppe convexe distingue asymétrie des bornes locales, rang réel faible, géométrie nouvelle ≠ signal.
- 147. [20261206_s3r_exotic_hurdle](../../../results/experiments/20261206_s3r_exotic_hurdle/REPORT.md) : Décomposer mouvement/hausse conditionnelle n'aide pas : plats très rares, cible canonique préservée. Antécédent des cibles factorisées.
- 148. [20261206_s3r_exotic_imbalance](../../../results/experiments/20261206_s3r_exotic_imbalance/REPORT.md) : Pondération logistique par classe, uniformes et permutées, même seuil ; pas de gain vs Ridge ni attribution aux poids.
- 149. [20261206_s3r_exotic_inlay](../../../results/experiments/20261206_s3r_exotic_inlay/REPORT.md) : Coïncidences des impulsions centrées sous produit des marges ; fenêtres chevauchantes non indépendantes, control décalé concurrent.
- 150. [20261206_s3r_exotic_jointstate](../../../results/experiments/20261206_s3r_exotic_jointstate/REPORT.md) : Alphabet signe×amplitude par sorties jointes et marginalisation des deux hausses ; amplitude future seulement en supervision, pas de gain vs amplitude permutée.
- 151. [20261206_s3r_exotic_knot](../../../results/experiments/20261206_s3r_exotic_knot/REPORT.md) : Choix du choc pondéré par volume change frontières mais témoin volume désaligné reproduit l'essentiel ; pas d'attribution.
- 152. [20261206_s3r_exotic_knotword](../../../results/experiments/20261206_s3r_exotic_knotword/REPORT.md) : Pile de boucle qualifiée synthétiquement (BRAIDLOOP) puis échec marché contrôlé par file et permutation.
- 153. [20261206_s3r_exotic_lantern](../../../results/experiments/20261206_s3r_exotic_lantern/REPORT.md) : Graphe de visibilité horizontale et réflexions, comparés à blocs réordonnés ; pas de gain, obstacle structurel ≠ signal.
- 154. [20261206_s3r_exotic_lastprint](../../../results/experiments/20261206_s3r_exotic_lastprint/REPORT.md) : Médiane 3/5 fins M1 et écart dernier point : perte vs CUT plein, possible dépendance à la définition de cible close réel, pas une preuve de carnet.
- 155. [20261206_s3r_exotic_lattice](../../../results/experiments/20261206_s3r_exotic_lattice/REPORT.md) : Blocs et ordre : témoins gardent terminal ; version multiscale ponctuellement supérieure sans contrôle apparié initial.
- 156. [20261206_s3r_exotic_latticecheck](../../../results/experiments/20261206_s3r_exotic_latticecheck/REPORT.md) : Contrôle multiscale de LATTICE : ordre chronologique bat inverse, pas tri par efficacité ni CUT ; attribution nécessaire.
- 157. [20261206_s3r_exotic_liquidclock](../../../results/experiments/20261206_s3r_exotic_liquidclock/REPORT.md) : Quarts de volume calculables après fermeture, témoins poids tournés et durée uniforme ; pas un découpage disponible avant clôture.
- 158. [20261206_s3r_exotic_lobe](../../../results/experiments/20261206_s3r_exotic_lobe/REPORT.md) : Empilement supervisé par famille hors pli avec embargo interne et externe, groupes mélangés et témoin frugal sur même TRAIN second étage : échec.
- 159. [20261206_s3r_exotic_loom](../../../results/experiments/20261206_s3r_exotic_loom/REPORT.md) : Grille de 128 rangs tous distincts vs huit répétés : richesse nominale et diversité ne suffisent pas, répétition change pénalité.
- 160. [20261206_s3r_exotic_magnitude](../../../results/experiments/20261206_s3r_exotic_magnitude/REPORT.md) : Prédire amplitude continue puis signe, témoin binaire TRAIN même lot et amplitude permutée : pas de gain directionnel.

## Patterns utiles

- GAP et HINGE documentent bien avant les essais récents la décomposition ouverture/corps, à l'échelle minute avec compensation gardant toutes les clôtures : une réplique dans une nouvelle cohorte/échelle doit être présentée comme telle. LASTPRINT rappelle la dépendance au prix terminal, pas une preuve de spread.
- HURDLE, JOINTSTATE, MAGNITUDE avaient déjà séparé présence/amplitude et direction, sans exploiter de réponse future à l'inférence. La factorisation a besoin d'une classe informative, non dégénérée et détectable ; mieux modéliser une cible auxiliaire ne garantit pas la direction.
- LOBE et LOOM opposent têtes supervisées hors pli et grille large avec témoins appariés. KNOTWORD sépare qualification synthétique et transport. GLASS distingue gain de probabilité de décision ; LATTICECHECK donne un exemple où battre l'inversion ne suffit pas face au contrôle trié et au modèle simple.
