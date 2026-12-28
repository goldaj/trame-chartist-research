# Relecture étendue 017 — rangs 321–340

Snapshot `2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4`. 20 rapports intégralement lus, SHA conformes, 16 historiques de marché, trois qualifications et un diagnostic sans fit. Aucun score ancien reproduit, ni acquisition ni réserve.

- 321. [20261207_s3r_d1_macroseed](../../../results/experiments/20261207_s3r_d1_macroseed/REPORT.md): Deux éditions H.6 : révision de même observation distincte du nouveau mois, pas une preuve prédictive.
- 322. [20261207_s3r_d1_marktilt](../../../results/experiments/20261207_s3r_d1_marktilt/REPORT.md): Prime marque-indice du dérivé USDT distincte cible BTC/USD, horodatage initial non établi, aucun gain. Binance historique non réutilisé.
- 323. [20261207_s3r_d1_masonry](../../../results/experiments/20261207_s3r_d1_masonry/REPORT.md): Densités de niveaux tirées des clôtures horaires, pas des extrêmes continus ni volume ; nombreuses bascules sans gain.
- 324. [20261207_s3r_d1_massferry](../../../results/experiments/20261207_s3r_d1_massferry/REPORT.md): Transport cumulées prix-volume et différence de centres, fixture changement d'aire, témoins non dépassés.
- 325. [20261207_s3r_d1_mesh](../../../results/experiments/20261207_s3r_d1_mesh/REPORT.md): Ordre prix/volume décalé à l'intérieur du jour clôturé, témoins symétrique/rotation ; pas causalité ni gain.
- 326. [20261207_s3r_d1_midthread](../../../results/experiments/20261207_s3r_d1_midthread/REPORT.md): Médianes de paquets H1 vs première/dernière clôture, cible D1 réellement inchangée ; pas gain.
- 327. [20261207_s3r_d1_minimax](../../../results/experiments/20261207_s3r_d1_minimax/REPORT.md): Pondération du groupe TRAIN le moins bien prédit : Brier meilleur, direction non ; poids égaux mêmes décisions mais probabilités non identiques.
- 328. [20261207_s3r_d1_morph](../../../results/experiments/20261207_s3r_d1_morph/REPORT.md): Excès enveloppes âge-pénalisées, peu de bascules et aucune justification d'extension.
- 329. [20261207_s3r_d1_muffle](../../../results/experiments/20261207_s3r_d1_muffle/REPORT.md): Contraction filtrée volume : témoin compression seule meilleur en brut, pas de sélection a posteriori.
- 330. [20261207_s3r_d1_nestedkite](../../../results/experiments/20261207_s3r_d1_nestedkite/REPORT.md): Triplets de prix-volume plus dispersés que paires, peu de bascules, permutation meilleure ; pas gain établi.
- 331. [20261207_s3r_d1_nfcivintage](../../../results/experiments/20261207_s3r_d1_nfcivintage/REPORT.md): Vintages NFCI export bloqué : série actuelle révisable, ne pas refaire cette route ni imputer.
- 332. [20261207_s3r_d1_nowbook](../../../results/experiments/20261207_s3r_d1_nowbook/REPORT.md): Archive GDPNow redirection seule, aucun octet du classeur, ni preuve d'accès ni taille ; aucune relance ici.
- 333. [20261207_s3r_d1_oblique](../../../results/experiments/20261207_s3r_d1_oblique/REPORT.md): Arbre oblique vs axes : budget de candidats différent, gain de représentation et recherche confondus ; sous repère.
- 334. [20261207_s3r_d1_oilsync](../../../results/experiments/20261207_s3r_d1_oilsync/REPORT.md): Synchronie Brent/WTI directions, fréquence indépendante témoin, délai D+10 non vintage, aucun gain.
- 335. [20261207_s3r_d1_palimpsest](../../../results/experiments/20261207_s3r_d1_palimpsest/REPORT.md): Pondération amplitude uniquement TRAIN à cible fixe : chocs dégradent direction, calme baisse Brier mais pas direction ; aucune exclusion des jours agités.
- 336. [20261207_s3r_d1_palindrome](../../../results/experiments/20261207_s3r_d1_palindrome/REPORT.md): Miroir midi et témoins alignement/décalage, géométrie distincte et Brier non direction, aucun gain.
- 337. [20261207_s3r_d1_patchwork](../../../results/experiments/20261207_s3r_d1_patchwork/REPORT.md): Six familles riches sans observations indépendantes ; duplication compacte à échelle égale équivalente, diversité dégrade, pas réfutation universelle.
- 338. [20261207_s3r_d1_pathambig](../../../results/experiments/20261207_s3r_d1_pathambig/REPORT.md): Identité PATHAMBIG : deux parcours OHLC minimaux hypothétiques = 2R±b, déterministes corps/range ; pas ordre observé ni borne supérieure de variation vraie. Diagnostic sans fit.
- 339. [20261207_s3r_d1_pegscar](../../../results/experiments/20261207_s3r_d1_pegscar/REPORT.md): Persistance tensions USDC/USDT au-delà de fréquence, contrôle décalé meilleur ; pas de parité USD prouvée. Binance historique non réutilisé.
- 340. [20261207_s3r_d1_pendulum](../../../results/experiments/20261207_s3r_d1_pendulum/REPORT.md): Durées rangées dans suites de même signe, témoin décalage initial dégénéré corrigé avant fit ; pas gain, peu de bascules.

## Patterns utiles

- PATHAMBIG avait déjà donné une identité analytique importante : les deux chemins passant par les extrêmes dans des ordres opposés sont des fonctions du corps et de l'amplitude. Ne pas traiter ce calcul comme une nouvelle observation ou tester de nouveau les mêmes chemins supposés.
- PATCHWORK fournit un contrôle précieux de capacité effective : duplication à échelle égale équivalente, enrichissement de six familles non synonyme mais inférieur. NESTEDKITE et OBLIQUE distinguent agrandissement du vocabulaire et budget de recherche effectif.
- MINIMAX/PALIMPSEST : pondérations TRAIN et Brier améliorés ne garantissent pas la direction; ne pas modifier la cible en fonction de l'amplitude ou exclure des dates de SCORE. MIDTHREAD lisse uniquement les entrées, exactement la bonne séparation, sans gain.
- MACROSEED distingue révisions et nouvelles observations ; NFCIVINTAGE et NOWBOOK n'ont qualifié aucune série. Ne pas remettre en boucle les mêmes accès, ni substituer des valeurs révisées aujourd'hui. MARKTILT/PEGSCAR historiques Binance non réutilisés.
