# Backlog TRAME — maintenance et reprise scientifique

## 27 décembre 2026 · Reprise expérimentale sans archives manquantes

Jason demande de poursuivre avec les données disponibles plutôt que d'attendre les banques CUT/LTC/GLD. La référence et les réserves restent inchangées. Prioriser un test préenregistré à chaque cycle utile ; autrement changer de famille ou faire un contrôle synthétique explicitement identifié. Les témoins locaux doivent être appariés ; ne pas attribuer une comparaison agrégée à CUT/TWIN sans vecteurs exacts.

- [Alphabet conditionnel et durée dynamique](../results/experiments/20261227_d1_context_alphabet/REPORT.md) : 16 bras, 731 jours BTC, meilleur 52,38 %. Le gain relatif (+2,88 points face au témoin à durée dynamique) ne dépasse pas la référence. Ne pas retuner.
- [Compensation après impulsion](../results/experiments/20261227_d1_impulse_reversal_replication/REPORT.md) : quatre bras, 731 jours, 50,78 % contre 51,03 % comptes seuls. Réplication exploratoire après résultat connu, filtre causal. Ne pas retuner.
- Pour H+1, utiliser des lots historiques effectivement accessibles avant 2022 avec témoins locaux sur support commun ; sinon travailler sur un autre aspect de la représentation et ne pas annoncer un nouveau score horaire.

## Priorité du 11 décembre : tester ce qui peut faire sortir du plateau

Lire le [plan par horizon](../research/token_grammar/PRIORITE_SORTIE_PLATEAU_20261211.md). Priorité aux tests de fraîcheur et de source orthogonale à H+1, au modèle résiduel à J+1, et à la qualification des contrôles. Continuer les volets existants, pas de nouveau décompte de variantes.

## 8 décembre, 07 h 29 : élargir les grammaires, frontières et alphabets en parallèle

Jason demande de poursuivre les deux horizons en parallèle et d'explorer aussi les idées qu'il n'a pas proposées. Ne pas remplacer macro, musique, multi-échelles, routage ou variantes de décodeurs. Les axes ci-dessous sont des hypothèses à préenregistrer et à confronter à l'index, pas des résultats. Sans nouvelle tâche ni changement de cadence.

- **Frontières — CROSSREF (priorité H+1).** Une bougie peut écrire un « renvoi » vers une plage de prix quittée auparavant. Fermer un segment uniquement quand un retour observé réactive la plage ; s'il y a plusieurs plages, comparer une priorité FIFO à une priorité par recouvrement, fixées avant lecture. Témoin à mêmes âges et densité de frontières, mais références permutées dans le passé. Compter les renvois qui restent ouverts et vérifier que les deux règles produisent de vraies différences avant d'entraîner.
- **Alphabet — COUNTERFACT (priorité J+1).** Encoder les types de clauses qui résistent à une petite modification de leur bougie d'ancrage : remplacer une clôture d'entrée par une médiane de bougies fines déjà closes, ou retirer le pas dominant. Le token garde la clause et un masque de stabilité par échelle, non les labels modifiés. Cible et repère inchangés. Témoin de masque à taux de stabilité apparié, retardé ; contrôle de l'ablation de l'ancrage et de la stabilité seule. Séparer de TAPESHUT : on mesure ici la stabilité du **type de clause**, pas celle du signe d'un rendement.
- **Syntaxe — SPLITVOTE.** Décrire un même passé par deux analyses concurrentes, sans les réduire à un vote sur la prévision. Le token conserve les petites séquences où les deux analyses s'accordent et le coût requis pour transformer l'une en l'autre. Témoin : mêmes unités, longueurs et vocabulaires, ordre des correspondances permuté. Mesurer l'information ajoutée au-delà des deux lectures seules.
- **Information nouvelle — ASYNC.** Traiter l'âge d'une observation sur une autre place, son absence et le retour après silence comme des types distincts. Avant tout score, distinguer interruption du flux et absence réelle d'échanges ; si l'horloge de réception n'est pas attestée, rester en qualification. Comparer à un masque retardé et à une fusion sans âge. Ne jamais combler un trou avec une observation future.

Pour chaque essai : générer d'abord deux exemples synthétiques que le témoin confond et que le candidat sépare, puis tester séparément frontière, alphabet et décodeur sur la même information. Interrompre les retouches qui ne changent que les scores à la marge sans nouveau mécanisme. Les objectifs demeurent 60 % H+1 et 70 % J+1, réserve 2022–26 fermée.

## 8 décembre, 02 h 41 : distinguer taux fixe et variable avant l’appariement

- [H1-467](../results/experiments/20261208_s3r_exotic_auctionpairone/REPORT.md) détecte un deux ans à taux variable associé à un sept ans à taux fixe. Le filtre `Note` non indexé n’exclut pas les FRN. Avant modèle, refaire l’inventaire D1-379 en séparant `floating_rate` et recalculer les âges/événements communs. Ne pas convertir les heures XML en UTC sans qualification suffisante.

## 7 décembre, 22 h 37 : choisir une grammaire selon la situation

- Tester la demande de Jason sur archives alignées. Un oracle qui voit les labels mesure la complémentarité et ne prédit rien. D1-335 : 40 candidats, plafond oracle 81,66 %, le routage visible avant la clôture donne 54,122 % contre TWIN 54,521 %. Un pool plus large a du potentiel, pas de signal de routage établi.
- Répliquer le diagnostic sur le pool H1 élargi, distinct de la borne à sept familles H1-398 ; pour la suite, identifier des situations qui expliquent les erreurs résolues, définir les règles avant le test et garder le témoin sans contexte et un témoin désynchronisé. Aucun réglage rétrospectif du premier sélecteur, ne pas abandonner les grammaires emboîtées ou les autres axes.

## 7 décembre, 22 h 36 : grammaires à état et enchevêtrement

- Demande de Jason : le passé des tokens peut choisir la grammaire du suivant, sans fermer fictivement le fragment ouvert. Premier test : rupture/répétition selon les deux signes des fragments déjà clos, contre règles constantes et alternance indépendante. Mesurer fréquence, durée et stabilité, tester à H+1 et J+1.
- Distinguer ensuite trois mécanismes : **bascule** (état causal du parseur, hystérésis ou durée minimale), **emboîtement** (une règle parent ouvre une sous-lecture sur bougies plus fines, sans effet rétroactif), **enchevêtrement** (deux grammaires lisent en parallèle, leur désaccord est une entrée, sans choisir le résultat après coup). Pour isoler chaque effet, contrôler coûts, support, durées et fréquences, même modèle et même cible, comparer au même ensemble avec routage fixe/indépendant. Suivre règles jamais utilisées, temps ouvert, désaccord et corrections réelles. Cela reste dans l’axe prioritaire sans interrompre macro, multi-échelles ou les autres modèles.

## 7 décembre, 22 h 06 : la grille de grammaire devient prioritaire

- Prioriser le guide sur les deux horizons sans interrompre les autres axes, ni changer leur cadence. Le premier pilote factorisé n'a pas trouvé de gain attribuable aux liaisons. Étape suivante : règles typées transférables entre formes de surface inédites, avec contrôle de durée et d'ordre apparié. S'appuyer sur les deux tests synthétiques TYPECHECK, pas sur leur score comme preuve de marché.

## 7 décembre, 22 h : critères de grammaire et prochain pilote

- Lire la [grille et les tutos de grammaire](../research/token_grammar/GUIDE_BONNE_GRAMMAIRE_20261207.md). Dans les prochains cycles, en parallèle de macro et des nouvelles grammaires, préenregistrer le pilote de token factorisé : primitive + contexte + syntaxe, coupe fixe/adaptative croisée avec ordre réel/témoin, décodeur et budget identiques. Utiliser les critères causaux comme veto ; publier le prochain token séparément de la direction, et suivre le log-score en bits/origine si des probabilités comparables sont disponibles.

## 7 décembre, 21 h 45 : nouvelles sources et découpages

- BCE : inventorier les décisions, conserver horloges et unités distinctes et comparer les événements à une cadence appariée, sans ajuster sur les quatre cas pilotes choisis ni employer un bulletin rétrospectif comme donnée d'époque.
- SOFR : ne pas réoptimiser REPODISCORD ; conserver explicitement les trous, distinguer publication et valeur, utiliser les éditions d'époque si disponibles. Le contrôle Kp a fait son travail, ne pas optimiser de retard. Pour les grammaires, abandonner le retuning de CENSUS/WICKVETO/ORDERLOOM sur la même cohorte et tester un autre principe.

## 7 décembre, 21 h 15 : nouvelles décisions plutôt que nouveau vote

- Ne pas optimiser un sélecteur entre les sept décisions existantes pour atteindre 60 %. Essayer un capteur/une segmentation proposant de nouvelles décisions et mesurer les erreurs réparées et dégradées par opposition aux seuls taux de changement.
- Ne pas réoptimiser MARGINCAL, BLOCKMIN, BLOCKDAY ou ISSUETENSION sur le même panel. Pour GDPNow, ne pas refaire NOWCANON ni modéliser les deux exemples choisis ; obtenir une archive des mises à jour de composantes, horloges et droits. Les vues de Wikipédia ont une couverture temporelle de collecte vérifiée mais pas un millésime de disponibilité.

## 7 décembre, 20 h 15 : horloge de blocs et sources alternatives

- Étendre prudemment la qualification des heures d'arrivée avant tout backtest ; garder explicitement six confirmations versus six successeurs, compter les trous et comparer à une horloge fixe appariée. Ne pas prendre un seul épisode de halving pour une réplication.
- Fermer les routes actuelles GLD, ADS et GDPNow ; poursuivre M2 et chercher des sources alternatives qualifiables. Ni LIQUIDCLOCK ni FOOTREACT à retuner sur les mêmes plis. Continuer d'alterner modèles, sources et grammaires à chaque horizon.

## 7 décembre, 19 h 30 : prochains contrastes

- Ne pas réoptimiser la coupe BREATHCUT ni la pile ERASURE sur ces mêmes plis. Essayer de véritables frontières événementielles et un autre décodeur plutôt que de déplacer les seuils.
- GLD : qualifier définition/droits/heure du cours de clôture sponsor avant tout fit. ADS : ne pas reprober le ZIP de 164 Mio ; chercher des éditions séparées ou alterner avec d'autres capteurs. Conserver les pistes originales et les objectifs en parallèle. Réserve fermée.

## 7 décembre, 19 h 02 : fusion des sorties achevée, fusion des entrées à examiner

- Ne pas réoptimiser WHOLEFUSION. Séparer fusion des prévisions et grammaire commune avec prix, volume et publications intégrés selon horloges observables ; ajouter des sources qualifiées, pas des étiquettes d'absence. Tester apprentissage conjoint et ablations par famille.
- Conserver les branches nouveaux découpages et modèles, macro, multi-échelles et capteurs exotiques en parallèle. M2 : [226 publications datées](../results/experiments/20261207_s3r_d1_m2manifest/REPORT.md) mais pas autant de mesures nouvelles ; halving : [en-têtes d'un repère vérifiés](../results/experiments/20261207_s3r_exotic_heightpage/REPORT.md), hauteur continue à qualifier.

## 7 décembre 2026 · Cinq découpages et lecture des sous-bougies

Conserver le contraste de synchronisation des couloirs horaires (+0,827 point face au retard) comme hypothèse pour une réplication sur une cohorte indépendante à définir. Les sous-bougies ont déjà été testées, avec 100 % de couverture sur les deux horizons. Le modèle à deux échelles n'a franchi le seuil de qualification à aucun horizon. Les comparaisons de géométrie à venir doivent distinguer un gain de synchronisation d'un gain sur CUT. [Résultats](../results/experiments/20261207_boundary_grammars/REPORT.md) · [Transfert d'échelle](../results/experiments/20261207_boundary_grammars_intrabar/REPORT.md)

## 7 décembre, 18 h 35 : frontières, grammaires et types de modèles

- [Laboratoire segmentation](../research/token_grammar/SEGMENTATION_LAB_20261207.md) : construire un pilote distinct après TWOPULSE (double horloge semi-markovienne ou parseur d'arbre causal), pas une variation de seuil rechoisie. Isoler découpage et décodeur avec bras appariés, segments ouverts sans fuite et cible fixe.
- Les deux boucles alternent avec la macro, les nouveaux capteurs et les autres grammaires. Ne pas traiter des millions de bougies répétant le même état macro comme millions d'observations indépendantes. Ne pas modifier le budget ni la réserve.

## 7 décembre, 18 h 27 : macro élargie en parallèle

- [Atlas macro étendu](../research/data/MACRO_CROSS_ASSET_ATLAS_20261207.md). Qualifier S&P 500 et GLD à leurs vraies horloges, macro datée (M2, emploi), adjudications et horloge de hauteur/difficulté BTC ; variations inattendues à tester séparément avant interactions. Ne pas traiter les multiples bougies autour d'un seul halving comme des observations indépendantes de halvings.
- [TWOPRESS D1](../results/experiments/20261207_s3r_d1_twopress/REPORT.md) : 52,859 %, sous TWIN et sous les sources seules. Pas de retouche des seuils. Maintenir les essais exotiques et multi-échelles.

## 7 décembre, 18 h 20 : capteurs nouveaux, pas de retouche des références

- Ne pas réoptimiser MISALIGN, MUFFLE, SHADOWLINK ou CARRYTURN sur les mêmes plis. Maintenir les deux volets, avec des essais multi-échelles en parallèle des autres familles ; tester en priorité une information non réductible au dernier cours ou une règle de décision réellement différente.
- Ne pas relancer la route Blockscout refusée dans LOGWINDOW. Exiger une source gratuite distincte avec disponibilité datée et provenance vérifiable. Réserves, cohortes de comparaison et objectifs inchangés.

## 7 décembre, 17 h 50 : changer de mécanisme après SEAM, TWINSHORE et ISLANDFLOOD

- H1 : ne pas régler a posteriori les coutures minute ni la divergence des masses. Alterner un axe multi-échelle et un capteur orthogonal, témoins appariés, en gardant la campagne de bande TAPELOT28 close.
- D1 : une décision différente sur 1 826 pour ISLANDFLOOD ne justifie pas de recherche de seuil sur la même évaluation. Diversifier la structure de décision ou qualifier un millésime d'époque avant tout apport stablecoin. Cibles et réserves inchangées.

## 7 décembre, 17 h 00 : collecte H1 close ; D1, exiger un millésime

- H1 : [TAPELOT28](../results/experiments/20261207_s3r_exotic_tapelot28/REPORT.md) clôt la collecte. Ne pas déclencher le fit de rafales prévu, ne pas demander le 31 janvier dans cette campagne, ne pas modifier les caps. Priorité à de nouveaux mécanismes exotiques/multi-échelles ou à une source réellement différente. Toute réutilisation des heures tape doit partir d'une nouvelle hypothèse et ne pas reprendre le seuil ou les résultats promis par cet essai incomplet.
- D1 : ne pas joindre `SplyCur` actuel sur la seule date ni par décalage arbitraire. Achèvements USDC après 2021 dans ce millésime, aucun CSV d’époque sur les deux chemins vérifiés ; rechercher un autre millésime/source ou revenir aux capteurs vérifiés. Kraken qualifié sur un seul bloc, pas de campagne dense ouverte. Cibles et réserves inchangées.

## 7 décembre, 16 h 30 : borne de calendrier H1 et accès à un bloc Kraken

- [TAPEFINALGATE](../results/experiments/20261207_s3r_exotic_tapefinalgate/REPORT.md) : 155,38 MiB, 4/5 TRAIN et 1/4 MONITOR requis. 22 août/26 septembre dans l’ordre, pas de réessai ou substitution, cap 8/192 MiB, point suivant 176. Abandonner le calendrier s’il ne reste plus assez de dates ou de budget.
- D1 : [KRAKENEDGE](../results/experiments/20261207_s3r_d1_krakenedge/REPORT.md), un bloc qualifié, pas un corpus ; chiffrer coût et couverture avant extension. [COMMONMISS](../results/experiments/20261207_s3r_d1_commonmiss/REPORT.md) trouve de la diversité brute ; la règle [COLDVOTE](../results/experiments/20261207_s3r_d1_coldvote/REPORT.md) n’en fait pas un gain, ne pas réoptimiser ses seuils. Poursuivre les autres essais.

## 7 décembre, 16 h 00 : bande H1, marge étroite ; D1, diversifier après BENDTIME

- H1 [TAPELIMIT](../results/experiments/20261207_s3r_exotic_tapelimit/REPORT.md) : il faut encore 10/12 TRAIN et 2/5 MONITOR, 67,56 MiB restants. Prochain lot 19 décembre 2019 seul puis coût et couverture avant de continuer. Maintenir 8/192 MiB, revue à 160 et arrêt si impossible. Les échecs ne sont ni remplacés ni réessayés.
- D1 : [BENDTIME](../results/experiments/20261207_s3r_d1_bendtime/REPORT.md) et [QUEUEWALK](../results/experiments/20261207_s3r_d1_queuewalk/REPORT.md) sous TWIN. Garder les sorties multi-échelles comme contrepoints et inventer un autre capteur ou mécanisme, sans régler l’arbitrage sur la même cohorte. Poursuivre les deux familles en parallèle ; réserves fermées.

## 7 décembre, 15 h 30 : chercher des décisions nouvelles, pas un arbitrage impossible

- [MULTIGATE H1](../results/experiments/20261207_s3r_exotic_multigate/REPORT.md) et [D1](../results/experiments/20261207_s3r_d1_multigate/REPORT.md) : aucun sélecteur entre les six sorties par horizon n’atteint l’objectif même en connaissant la réponse sur la cohorte. Ne pas optimiser cet arbitrage. Essayer des représentations ou données susceptibles de changer des décisions que toutes ces sorties partagent ; ne jamais utiliser les erreurs du mois évalué dans l’encodeur. Continuer les pistes exotiques et multi-échelles en parallèle.
- H1 bande Binance : [TAPEMID](../results/experiments/20261207_s3r_exotic_tapemid/REPORT.md), 97,33 MiB, 20 dates TRAIN et six MONITOR. Prochain ordre gelé : 16 mai et 20 juin 2019, deux dates par lot au maximum, cap 8/192 MiB inchangé, revue à 128. D1 calendrier Bitfinex suspendu ; chercher une source dense avant de reprendre.

## 7 décembre, 15 h 00 : conserver les contrôles de départ et ouvrir d'autres mécanismes

- [FIRSTPEAK](../results/experiments/20261207_s3r_exotic_firstpeak/REPORT.md) isole la chronologie des deux extrêmes à OHLCV inchangé ; échec directionnel H1. Ne pas chercher de permutation gagnante. Un transfert D1 sans réglage peut clore cette famille avant une idée indépendante. Ne pas répéter WICKCHOIR ni SWITCHBACK.
- H1 bande Binance : 648 h qualifiées, 91,43 MiB après le point de revue H1-334. Prochaine date dans l’ordre gelé, 21 mars 2019, vérification unitaire sous limite 8 MiB et budget dur de 192 MiB inchangés, puis recenser les coûts. Ne pas rouvrir ni remplacer les refus.
- D1 : [TAPEGATE](../results/experiments/20261207_s3r_d1_tapegate/REPORT.md) suspend le calendrier Bitfinex, pas la recherche D1. Priorité à un vrai capteur dense ou un mécanisme orthogonal. Toutes les réserves restent fermées.

## 7 décembre, 14 h 57 : suspendre le calendrier sparse D1

- [TAPEGATE](../results/experiments/20261207_s3r_d1_tapegate/REPORT.md) : arrêter les GET Bitfinex date par date pour le quotidien. Le plafond de 52 origines même optimiste ne permet pas le seuil de 90. Chercher une source quotidienne plus dense et causale ; continuer les grammaires exotiques et le multi-échelle. H1 tape distincte : 648 h, 91,43 MiB, limites inchangées.

## 7 décembre, 14 h 30 : changer le mécanisme des prochains tests

- Multi-échelle : [WICKCHOIR H1](../results/experiments/20261207_s3r_exotic_wickchoir/REPORT.md) et [D1](../results/experiments/20261207_s3r_d1_wickchoir/REPORT.md) n'ont pas battu les références. N'empile pas les mêmes produits : prochaine idée, tester en priorité un passage de régime entre échelles (conditionner, plutôt qu'additionner) sur les mêmes horloges closes et face à un témoin désaligné. Alterner avec les autres pistes.
- H1 bande Binance : [audit](../results/experiments/20261207_s3r_exotic_tapereview/REPORT.md) effectué à 85,22 MiB, 16 jours TRAIN et 6 MONITOR. Une seule nouvelle date de l’ordre gelé, 17 janvier 2019, tient sous 96 MiB en pire cas ; refaire le point avant tout lot excédant la prochaine marge. Ne pas traiter novembre/décembre comme TRAIN.
- D1 : [SIXTAPE](../results/experiments/20261207_s3r_d1_sixtape/REPORT.md) qualifie une fenêtre, pas une grammaire. Figer un petit calendrier apparié avant d’étendre sur Bitfinex ; pas de mélange des quotes, pas de fit sans couverture prévue.

## 7 décembre, 14 h 12 : multi-échelle en parallèle, pas en remplacement

- H1 et D1 : alterner les familles exotiques et les sources indépendantes avec le chantier multi-échelle. [TRISCOPE H1](../results/experiments/20261207_s3r_exotic_triscope/REPORT.md) ne dépasse pas CUT de manière robuste ; [TRISCOPE D1](../results/experiments/20261207_s3r_d1_triscope/REPORT.md) est sous TWIN. Aucun changement de référence.
- Prochain essai multi-échelle : ratios de mèches et volumes normalisés par lieu/échelle, signal de concordance ou désaccord entre échelles sur clôtures disponibles uniquement. Comparer à l’échelle native, aux fenêtres fines/grosses, à l’identité de largeur et à un témoin qui casse les interactions. Pas de réglage sur la réserve 2022–2026.
- Poursuivre les autres chemins : H1 tape vérifiée à 552 h, 75,49 MiB, prochain lot 14 novembre et 12 décembre 2019, revue à 96 MiB ; D1 qualification de bande signée puis capteurs réellement complémentaires, sans changer les portes de couverture.

## 7 décembre, 14 h 00 : qualifier deux horloges sans promettre de signal

- Poursuivre les lots Binance 2019 par deux : 65,10 MiB sur 192, audit à 96, max 8 MiB par date ; 18 jours TRAIN et six MONITOR restent nécessaires au minimum. Aucun remplacement du 4 ou 11 juillet ; noter les coûts et trous. Prochains jeudis : 8 août et 12 septembre, puis les autres dates du tour selon calendrier. Le cap peut sous-représenter les jours de forte activité, à documenter plutôt que relâcher pour obtenir un score.
- D1 : [Bitfinex](../results/experiments/20261207_s3r_d1_twosidehour/REPORT.md) fournit la deuxième bande signée ; avant FLOW-D1 vérifier la couverture de six heures terminées sur dates prédéfinies, distinguer temps d’exécution et réception, et comparer ratios par place sans additionner USD et USDT. Témoin de même dimension sans signe ; porte de 5 % de désaccords pondérés vérifiée sur TRAIN seulement. Si la couverture ne permet pas l’essai, ne pas substituer un proxy non signé.
- Le nombre de cycles et le nombre de bras ne disent pas combien de tests sont indépendants. Dédoublonner les décisions et conserver la comparaison brute vs confirmation. Réserves fermées.

## 7 décembre, 12 h 57 : continuer les lots annoncés et ne pas optimiser sur les réserves

- Calendrier 2019 [TAPECALENDAR](../results/experiments/20261207_s3r_exotic_tapecalendar/REPORT.md) : 39 jeudis TRAIN et 13 MONITOR, 23 origines au plus par jour, structure fixe. Plafond 8 MiB/date et 192 MiB supplémentaires, 15,61 MiB transférés à ce relevé ; bilan à 48 MiB. Garder la date du 4 juillet comme non qualifiée sans la remplacer ni réessayer. Prochain ordre : premier jeudi d’août puis de septembre (avril et octobre déjà qualifiés), ensuite premier jeudi de novembre puis décembre, selon cadence/alternance déclarée.
- Faire un registre de budget avant de dépasser 48 MiB, et reporter la date d'acquisition, les empreintes, les refus et les trous. Seuil minimum 720 origines TRAIN et dix journées MONITOR sur au moins deux mois. Le pilote de rafales doit comparer marges horaires, ordre intra-minute perturbé et véritable retard d’une heure ; pas d'horloge de réception inventée.
- Ne pas promouvoir les petit gains de lexique ni régler la puissance sur les mêmes données en boucle. Diversifier les capteurs D1. Les réserves demeurent fermées ; la réussite future doit se constater en confirmation indépendante et non à partir du maximum exploratoire.

## 7 décembre, 11 h 37 : distinguer exécutions, profondeur et disponibilité

- [PRINTTAPE](../results/experiments/20261207_s3r_exotic_printtape/REPORT.md) qualifie une journée spot de 2019. Tester le recoupement OHLCV avant d’étendre avec un petit calendrier fixé de jours pré-2022, quotas et tailles bornés. Mesurer taille des lots, nombre d’impressions et proportions signées ; conserver horloge exchange seulement et témoins de délais. Une journée ne suffit pas pour entraîner ; le flux de transactions n'est pas un carnet.
- Veiller à ce que les témoins cassent le mécanisme de l'expérience et pas seulement sa notation : [PHASEKEY](../results/experiments/20261207_s3r_d1_phasekey/REPORT.md) résout l'alias de rotation globale ; [PRISMFIELD](../results/experiments/20261207_s3r_exotic_prismfield/REPORT.md) utilise au contraire un alias volontaire pour contrôler la fausse largeur.
- Écarter les archives de carnet massives et les agrégats de latence dont la disponibilité n'est pas prouvée. En D1, les votes récents n'ajoutent pas de signal ; privilégier des capteurs aux erreurs différentes. Aucun accès aux réserves ni réglage sur elles.

## 7 décembre, 10 h 37 : couverture du carnet et priorité aux signaux indépendants

- Carnet : privilégier la qualification métrique de l'API replay publique plutôt qu'un deuxième essai du CSV. Une reconstruction peut perdre son état au milieu d'une minute ; avant un fit, estimer trous et réinitialisations sur des dates fixées, avec les temps de réception, sans republier données brutes ni extrapoler. Aucun contournement de refus ni source payante.
- GBTC : les deux trimestres appariés ne fournissent aucune nouvelle émission ; ne pas convertir un agrégat trimestriel en événement disponible avant publication ni prendre ces parts pour des achats spot. Éviter les essais sans couverture suffisante.
- Nommer chaque expérience par ID et mécanisme pour éviter la confusion (PRISM et STRATUM réutilisés comme libellés, mécanismes distincts) ; vérifier tôt qu'un témoin n'est pas algébriquement identique. Conserver le plan de confirmation indépendant et le suivi de taille/durée apparié.

## 7 décembre, 09 h 37 : passer à d'autres sources sans rejouer les mêmes impasses

- CFTC : qualification et tests initiaux H1/D1 terminés, pas de signal directionnel établi. Ne pas réoptimiser la représentation sur les mêmes dates sans mécanisme réellement différent.
- Carnet de Bitstamp : attendre une identification officielle du domaine de distribution ou une source indépendante en accès libre. Ne pas répéter le GET qui renvoie la redirection. Préserver la distinction réception/exchange et interdire la publication du carnet.
- Priorités : GBTC, uniquement après preuve de couverture et d'heure de disponibilité ; tests de nouvelles grammaires et nouvelles données orthogonales. D1 : éviter de concentrer l'arbitrage dans les seuls désaccords multiples des mêmes candidats. Garder la recherche de taille/durée appariée, pas de réutilisation des réserves.

## 7 décembre, 08 h 38 : passer de la variété à des données datables

Étendre la qualification CFTC aux millésimes 2020–21 dans des lots frugaux, garder les trous et ne pas traiter le pied d'archive comme l'horodatage de la première diffusion. Piste GBTC séparée : vérifier l'exhaustivité des Item 3.02, versions et disponibilité avant fit. Si couverture insuffisante, continuer à chercher un capteur orthogonal plutôt que d'élargir un modèle sur les mêmes champs. La [surcouche de largeur](../results/experiments/20261207_s3r_d1_wideband/REPORT.md) ne gagne pas en direction et les [retours à l'équilibre](../results/experiments/20261207_s3r_d1_dyckwalk/REPORT.md) ne battent pas leurs témoins. Conserver les réserves, seuils et horizons.

## 7 décembre, 07 h 38 : une grande marge de changement peut aussi coûter des points

[GAPMAP](../results/experiments/20261207_s3r_d1_gapmap/REPORT.md) exclut le pari sur un seul quintile de risque pour atteindre 70 % à partir du TWIN actuel, même avec les réponses. [PAPERFOLD](../results/experiments/20261207_s3r_d1_paperfold/REPORT.md) montre le revers : 23,76 % du poids équilibré changé et −3,32 points. Chercher des capteurs aux erreurs différentes, pas seulement des bascules nombreuses ; les contrôles doivent préserver la couverture et casser spécifiquement le mécanisme annoncé. Ne pas sélectionner les régimes sur cet audit ni traiter des témoins légèrement devant comme une validation. Continuer les familles musicales, géométriques et externes en alternance, avec un test causal de disponibilité pour les séries publiques. Aucun accès aux années réservées.

### Source externe en qualification : créations GBTC

[TRUSTCLOCK H1-260](../results/experiments/20261207_s3r_exotic_trustclock/REPORT.md) : 3 dépôts EDGAR originaux, différente date entre période et acceptation, création proportionnelle ≠ achats spot. Inventaire des Item 3.02 et amendements à étendre avant un pilote D1, si couverture suffisante. Prévoir témoin date seule et magnitude permutée, aucun récit sur le flux spot.

### Nouvelle source à qualifier : CFTC 133741

[Qualification H1-257](../results/experiments/20261207_s3r_exotic_cotfootnote/REPORT.md) : exploiter les dates de mise à jour de la page TFF, pas l’index par date de situation. Cinq exemples vérifiés ; collecte exhaustive et contrôle des révisions à faire avant tout fit.

[Positions TFF CME Bitcoin, contrat 133741](https://publicreporting.cftc.gov/Commitments-of-Traders/TFF-Futures-Only/gpe5-46if). Une seule étude frugale pré-2022 : longs moins shorts des fonds à levier rapportés à l'intérêt ouvert, changement entre deux rapports effectivement disponibles. Contrôles date/âge sans positions, et un rapport de retard. Distinguer dates de situation (souvent mardi) et disponibilité ; le [calendrier de rattrapage 2019](https://www.cftc.gov/PressRoom/PressReleases/7864-19) invalide un retard constant de trois jours. Vérifier dates et horodatages avant d'utiliser la série ; exclure les plages non prouvées ou les traiter séparément par une disponibilité conventionnelle conservatrice explicitement étiquetée. Le code concurrent Cboe n'est pas le CME. Aucun gain mesuré, pas de signal de marché actuel.

## 7 décembre, 06 h 38 : ne pas confondre variété des votes et correctabilité réelle

[ROLLCALL](../results/experiments/20261207_s3r_d1_rollcall/REPORT.md) : la règle des trois voix ne peut pas atteindre 70 % même avec sélection parfaite (57,85 %). Tester un nouveau capteur seulement s’il ajoute une masse équilibrée suffisante de décisions ou si un contrôle de disponibilité le distingue réellement ; viser un mécanisme qui corrige les erreurs sans trop abîmer de réponses justes. [CROSSTALK](../results/experiments/20261207_s3r_d1_crosstalk/REPORT.md) est une piste exploratoire, mais refaire la même expérience sur les mêmes dates ne constitue pas un test indépendant. Prix relatifs USDC/USDT, rapport de volatilité des actions et Brent/WTI sont épinglés ; éviter des variations de délai opportunistes. Musique et capacité restent des familles parmi d'autres, conserver les références, les réserves et les contrôles.

## 7 décembre, 05 h 38 : assez de corrections, pas seulement assez de désaccords

[Audit D1](../results/experiments/20261207_s3r_d1_correctionaudit/REPORT.md) : calculer le potentiel brut et réellement couvert par les erreurs de TWIN avant d'ajouter un arbitre ; pas de sélection à partir des réponses. Les fichiers CPI/emploi permettent la date d'observation d'un chiffre publié, mais pas de consensus, et ne documentent pas toutes les corrections futures. Ne pas répéter des versions court/long de ces grammaires sans donnée nouvelle. Les archives mark/index sont désormais prêtes avec empreintes ; tester un nouveau mécanisme ou une autre observation, pas remuer la même prime après les résultats négatifs. N'augmenter la taille du modèle que sur une comparaison causale et contrôlée. Préserver les partitions et les métriques.

## 7 décembre, 04 h 38 : vérifier l'information avant de complexifier le token

Les deux contrôles musicaux [POLYMETER](../results/experiments/20261207_s3r_exotic_polymeter/REPORT.md) et [OVERTONE](../results/experiments/20261207_s3r_d1_overtone/REPORT.md) n'isolent pas un rythme directionnel. Ajouter un autre rythme seulement s'il a une différence mesurable, notamment avec de nouvelles données horodatées. Les [traversées D1](../results/experiments/20261207_s3r_d1_palimpsestgrid/REPORT.md) touchent assez de décisions mais dans le mauvais sens. Privilégier un nouveau capteur documentant le moment où l'information devient réellement observable. Des signaux retardés WTI, ETH/BTC et frais réseau sont déjà testés ; ne pas les balayer à nouveau sans mécanisme différent. Garder les deux horizons, les tests causaux et la réserve fermée.

## 7 décembre, 03 h 36 : qualifier le pouvoir correctif, pas seulement la nouveauté mécanique

[CIRCUIT](../results/experiments/20261207_s3r_exotic_circuit/REPORT.md) : 95 vecteurs ont théoriquement assez de désaccords utiles avec CUT, aucun n'en dispose en pratique sans erreurs nouvelles. [FORKTEST D1](../results/experiments/20261207_s3r_d1_forktest/REPORT.md) fixe le coût illustratif d'alertes fausses sur des décisions justes. Appuyer en priorité les familles qui apportent une information non redondante et vérifiable au moment de la décision. Si un modèle auxiliaire ne modifie presque pas les décisions face au témoin à budget égal, ne pas grossir encore le réseau sans signal différent. Alterner les inspirations musicales et non musicales, documenter les négatifs, garder fenêtre et seuils officiels intacts.

## 7 décembre, 02 h 37 : séparer le potentiel théorique de la capacité à choisir

Le [vote horaire](../results/experiments/20261207_s3r_exotic_union/REPORT.md) et le [vote quotidien](../results/experiments/20261207_s3r_d1_union/REPORT.md) montrent qu'une sélection correcte a posteriori n'est pas nécessairement identifiable avant la décision. Les premiers [arbitres](../results/experiments/20261207_s3r_exotic_arbiter/REPORT.md) ne fournissent pas cette preuve. Ne pas retuner les seuils sur l'historique déjà observé ; tester de nouvelles informations qui séparent les désaccords réellement utiles, avec une date de disponibilité vérifiable. Garder les deux horizons, les tests négatifs et une seule expérience active par horizon.

## 7 décembre, 01 h 33 : privilégier les nouveaux signaux et les témoins directs

[Audit D1 étendu](../results/experiments/20261206_s3r_d1_century/REPORT.md) : ne pas confondre nombre de scores, nombre de décisions réellement distinctes et nombre d'expériences indépendantes. [TESSELLA](../results/experiments/20261207_s3r_d1_tessella/REPORT.md) suggère qu'une réécriture peut changer suffisamment de décisions sans ajouter de justesse : rechercher une information non réductible au socle et mesurer séparément l'activation du mécanisme, le gain de direction, et le Brier. Laisser les seuils et réserves intacts. Pour les sources publiques, préférer d'abord celles dont l'heure originale de publication peut être documentée.

## 7 décembre, 00 h 31 : chercher de vraies différences de décision

Mesurer la masse de décisions que le candidat modifie avant d'investir dans une famille. Une petite masse exclut un gros gain sur la cohorte étudiée, mais une grande masse ne garantit rien : [119 champs D1](../results/experiments/20261206_s3r_d1_crosscut/REPORT.md) changent 30 % des décisions et perdent face à TWIN. Continuer à isoler des informations nouvelles, privilégier les témoins qui annihilent précisément le mécanisme annoncé et garder intactes les périodes réservées.

## 6 décembre, 23 h 30 : éviter les alias après audit

Continuer à explorer des familles distinctes. Avant d'augmenter la capacité, isoler une information que le témoin ne reconstruit pas et enregistrer un test qui peut l'infirmer. L'amélioration du Brier d'un événement de volume ne suffit pas pour promouvoir une grammaire de direction. Conserver les mêmes scores, périodes et règles de gel.

## 6 décembre, 22 h 56 : après les pilotes musicaux

Conserver le [laboratoire des rythmes](../research/token_grammar/RHYTHM_LAB_20261206.md), mais poursuivre les familles non musicales en parallèle. Ne pas répéter des transpositions du même motif sans risque testé distinct. Épingler les sources EUR et réseau ; distinguer la date de fin de bougie ou de journée réseau de la disponibilité historique réelle, qui n'est pas prouvée par une capture actuelle. Garder mêmes cibles, réserves et critères. Les transformations qui décrivent mieux le passé doivent toujours battre le témoin sur la prévision, pas uniquement sur une fixture.

## 6 décembre, 22 h 04 : élargir par famille

[Atlas et témoins](../research/token_grammar/EXOTIC_ATLAS_20261206.md) : premières priorités DIEDRE (H1, ordre des actions) et MOSAÏQUE (D1, graphes de revisites). Changer de famille régulièrement ; comparer à un témoin simplifié et à une destruction de l'information spécifique ; n'augmenter le nombre de paramètres qu'en fonction de ce que le pilote permet d'apprendre. Garder les références et la validation indépendante inchangées.

## 6 décembre, 21 h 22 : transfert entre plateformes

L'utilisateur a autorisé les historiques BTC des dépôts et les nouvelles sources publiques gratuites, avant 2022 uniquement. [Inventaire](../research/data/BTC_VENUE_INVENTORY_20261206.md). Réutiliser les archives vérifiées plutôt que re-télécharger. Prochaine question : les écarts entre places améliorent-ils **la prévision canonique** à seuil, dates et TRAIN comparables ? Garder les contrôles d'heure de disponibilité et les replis sur couverture manquante. Les diagnostics de transfert XV01–03 et VENUE-D1 ne sont pas un test hors période ; ils ne changent ni les objectifs ni les réserves.

## 6 décembre, 20 h 32 : H1-125 et D1-49

Conserver CUT (55,71 %) et TWIN (54,52 %) comme références exploratoires, pas comme modèles confirmés. Priorité : récapituler les comparaisons journalières avec les témoins et dédupliquer les décisions ; privilégier des informations non redondantes. Réserver les futurs essais de capacité au même corpus, avec témoin de même largeur et budget ; ne pas multiplier les variantes de clôture après les diagnostics H1/D1. Ne pas ouvrir les réserves ni changer la cible sur la base de ces diagnostics.

## 6 décembre, 20 h 05 : diagnostic du prix de départ
[ANCHORMARK H1-120](../results/experiments/20261206_s3r_exotic_anchormark/REPORT.md) : à modèles figés, le contraste plein–censuré passe de +1,37 à −1,62 point si seul le départ est évalué à la médiane des cinq clôtures M1 ; l’arrivée ne produit pas cet effet. Maintenir le score canonique CUT à 55,71 % et traiter la grille comme diagnostic séparé. Ne rien inférer sur le carnet ou une rentabilité. D1 jusqu’au cycle 43 : meilleur score brut 55,23 %, non confirmé. Aucune réserve ouverte.

## 6 décembre, 18 h 25 : bilan H1-100 et D1-23
[Audit des 100 cycles horaires](../results/experiments/20261206_s3r_exotic_century/REPORT.md) : 289 décisions distinctes, aucun gain robuste sur CUT (55,71 %) à cohorte appariée. En journalier, meilleur point exploratoire 54,56 % ; aucun gain établi sur COMPASS-D1 (53,52 %). [Correction par états](../results/experiments/20261206_s3r_d1_residual/REPORT.md) : 50,14 % contre 54,52 % sans correction. Suite : prioriser des informations non redondantes, sans ouvrir de réserve. Objectifs 60 % H1 et 70 % D1 non atteints.

Au 29/11/2026. P1 = important pour fiabilité, P2 = utile avant prochaine campagne, P3 = piste ultérieure. Aucun item scientifique n'autorise à lui seul un lancement.


**Mise à jour du 6 décembre 2026 :** SCI-00 en cours sur autorisation du propriétaire, cycles 1–90 terminés. Garder [CUT](../results/experiments/20261206_s3r_exotic_cut/REPORT.md) comme référence exploratoire (55,71 %). L’analyse GLASS (71) trouve un léger gain de Brier contre CUT pour CAIRN, mais pas contre PIVOT/ARC. Prochaine piste H1 : qualifier sur mondes synthétiques positifs et nuls des boucles imbriquées vs juxtaposées (audit 90 publié). Volet D1 (70 %) actif : douze expériences et un audit conjoint terminés, aucune amélioration établie; tester l'alignement d'un repère de prix au lieu d'optimiser le décalage d'un témoin. SCI-02 ouvert : aucun candidat franchissant 60 % et aucun test indépendant lancé; ne pas utiliser 2022–25 pour sélectionner ni ouvrir 2026.

| ID / priorité | Statut | Travail et critères d'acceptation |
|---|---|---|
| TECH-01 P1 | Fait | Synthèse README/AGENTS/STATUS, archive des anciens ordres, index résultats, main comme référence. |
| TECH-02 P2 | Différé par décision propriétaire | Identité/provenance données : contrôler empreintes à l'entrée de tous les runners, distinguer cohortes privées/publiques et refuser attribution incorrecte ; tests falsification. Ne pas toucher aujourd'hui. |
| TECH-03 P1 | Partiel | Récupérer archives historiques auprès de l'agent/poste qui les possède (S3.1G et autres runs ; voir results/README). Vérifier hashes des fichiers décompressés, ne pas inventer ni relancer pour combler les trous. Règle d'archivage des futures campagnes obligatoire ; modèle et vérificateur local disponibles. |
| TECH-04 P2 | Partiel | S3.1F/G corrigés, contrôle Git propre mutualisé. Finaliser la traçabilité des autres runners/checkpoints historiques : state hash final, environnement et code propre, compatibilité des panels, test de rejet d'une empreinte altérée. Ne pas réécrire les preuves V1. |
| TECH-05 P2 | Fait | CI globale, 47 workflows historiques archivés ; [run 46293363647](https://github.com/goldaj/trame-chartist-research/actions/runs/46293363647) sur `50ad96b` : 254 tests, 21/21 suites, aucun échec. Un test réel D1 exclu intentionnellement. Maintenir les campagnes en archive. |
| TECH-06 P2 | Différé | Audit complet contradictoire anti-fuite (timestamps, normalisation, origine, chevauchements, M1, données tardives). Tests adversariaux ; aucun holdout ouvert. |
| TECH-07 P3 | Fait | 32 branches secondaires vérifiées sans commit exclusif puis supprimées par le propriétaire ; seule main subsiste selon l'API GitHub. Aucun merge, tag ou suppression par l'agent. |
| SCI-00 P1 | **Premier chantier à la reprise** | S3-R : recommencer le cycle scientifique complet depuis le découpage des courbes et la conception de langages alternatifs. Qualifier plusieurs familles distinctes, comparer à information/contexte/budget contrôlés, rejouer les témoins historiques, archiver toutes les expériences et établir une sélection argumentée ou un No-Go. [Plan détaillé et critères de sortie](../research/token_grammar/NEXT_RESEARCH_CYCLE.md). |
| SCI-01 P1 | Intégré à S3-R | S3.1H calibration, robustesse et sampling M1 (stride 60, plafonds de réservoir, régimes). Auditer les biais avant les campagnes S3-R ; ne pas réoptimiser MONITOR ; mesurer dispersion et incertitude temporelle. |
| SCI-02 P1 | Intégré à S3-R | Protocole confirmatoire préenregistré avant toute nouvelle validation. Choisir une période véritablement indépendante, modèle/critères/témoins gelés et traitement de la multiplicité ; ne pas ouvrir 2026 sans autorisation explicite. |
| SCI-03 P2 | Intégré à S3-R | G4 patches, G5 bougies structurées, G6 événements, G7 codebooks appris, G8 multi-résolution et nouvelles familles à inventorier. Ne pas limiter la recherche à cette liste historique ni imposer leur ancien ordre. [Roadmap historique](../research/token_grammar/ROADMAP_20261026.md). |
| SCI-04 P2 | Après sélection S3-R | S4 capacité/profondeur, A4 Mamba GPU réel, A6 modèles temporels préentraînés et [LFM3](RESEARCH_IDEA_LOCAL_TRI_HYBRID_LFM3_20261103.md) : réévaluer état de l'art, licences, matériel, budget et qualité comparables. Pas de gain promis. |
| SCI-05 P2 | Pause | A7.5/6/7 : compléter robustesse/test indépendant/multi-actifs (or, indices, forex, actions, matières premières), disponibilité et droits de données. |
| SCI-06 P3 | Bloqué scientifiquement | Predictive v1 P1–P4 : uniquement après critères scientifiques satisfaits ; aucun trading réel. |

Ordre de reprise : SCI-00 (incluant SCI-01/02/03) avant SCI-04 ; SCI-05 selon le protocole et la disponibilité des corpus ; SCI-06 reste bloqué. Les tâches techniques ne valent pas autorisation de reprendre les campagnes. Mettre à jour cette table avec preuve, SHA, résultat, limites et décision à chaque reprise.

## 26 décembre 2026 — maintenance technique

- [x] Vérifier les scores et intervalles sur fixtures, conserver les transcriptions historiques et leurs corrections. Aucun changement de priorité scientifique. Voir [les commandes](../PROJECT_TOOLKIT.md).
