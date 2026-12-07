# TRAME · Sources macro datées (H1 et D1)

## M2 américain — liquidité lente, pas volume de transactions

Utiliser la [Fed H.6 datée](https://www.federalreserve.gov/releases/h6/) et éventuellement [ALFRED M2SL](https://alfred.stlouisfed.org/series?seid=M2SL) uniquement avec millésime explicite. Pour chaque édition, calculer croissance m/m, croissance sur trois mois et accélération à mois comparables à partir des chiffres de cette édition. État lent : reporter à l'origine uniquement la dernière publication acquise, âge exact et expiration après édition manquante selon un protocole gelé. Une date seule ne suffit pas pour l'annonce H1 ; pour l'état lent, prendre le jour UTC suivant. Horizons à tester séparément, expliciter l'absence de causation ou de rentabilité déduite.

La [Fed](https://www.federalreserve.gov/releases/h6/h6_technical_qa.htm) annonce en février 2021 un changement de fréquence et de présentation, avec des changements rétroactifs. Traiter avant/après séparément pour les effets d'annonce ; vérifier continuité et définition de M2 (ne pas confondre avec changement M1), ne pas recoller une série récente à des anciennes. Étape suivante : auditer deux éditions au voisinage du changement, puis qualifier suffisamment de mois publiés avant toute estimation ; au moins 30 éditions distinctes TRAIN et 12 MONITOR pour un test de l'état lent, une cohorte large de bougies n'augmente pas ce nombre.

## Emploi américain — distinguer choc et état

[Archives Employment Situation du BLS](https://www.bls.gov/bls/news-release/empsit.htm). H1 : distinguer réaction post-publication (heure et fuseau d'époque) et état du marché du travail ; ne jamais donner au modèle pré-publication le chiffre annoncé. D1 : comparer emploi privé/total, chômage et participation, puis révisions annoncées des deux mois précédents comme signaux distincts. Si pas de consensus archivé et horodaté, utiliser un écart à une norme calculée exclusivement sur le passé et le nommer comme tel. Restaurer les trous d'archive avant tout modèle qui prétend couvrir 2020. [WORKPRINT](../../results/experiments/20261207_s3r_exotic_workprint/REPORT.md) et [POLICYMIX](../../results/experiments/20261207_s3r_d1_policymix/REPORT.md) sont des contrôles historiques négatifs, pas des expériences à relancer.

## Comparaisons avant calcul

CUT/TWIN aux mêmes origines, macro seule, prix seul, combinaison et témoin retardé d'une édition ; distinguer période macro réellement éligible et toutes origines. Pour chocs et états, rapporter nombre d'éditions distinctes par pli et regrouper la dépendance temporelle dans les intervalles. Aucun jeu réservé ouvert. Priorité initiale M2 D1 / fenêtre et provenance emploi H1, puis transferts préenregistrés si utile. Continuer les autres familles en parallèle.

[Atlas étendu : marchés croisés, halvings et pistes exotiques](MACRO_CROSS_ASSET_ATLAS_20261207.md).
