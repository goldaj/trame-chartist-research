# Relecture étendue 021 — rangs 401–420

Snapshot `2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4`. 20 rapports intégralement lus, SHA conformes, 18 historiques de marché, un diagnostic et une qualification sans backtest. Aucun score ancien reproduit, ni acquisition ni réserve.

- 401. [20261207_s3r_exotic_backpressure](../../../results/experiments/20261207_s3r_exotic_backpressure/REPORT.md): Persistance désaccord prix-flux inter-marchés vs fréquence/réordre, très peu de bascules ; ni ordre individuel ni causalité.
- 402. [20261207_s3r_exotic_bendtime](../../../results/experiments/20261207_s3r_exotic_bendtime/REPORT.md): Transfert silhouette élastique sans réglage de J1, témoin cadence fixe meilleur, pas gain.
- 403. [20261207_s3r_exotic_bifurcation](../../../results/experiments/20261207_s3r_exotic_bifurcation/REPORT.md): Dominance signée de branches d'arbre régulier, témoin sans signe meilleur ; pas réfutation de toute segmentation adaptative.
- 404. [20261207_s3r_exotic_blindspot](../../../results/experiments/20261207_s3r_exotic_blindspot/REPORT.md): Mémoire erreurs côté/marge déjà résolues, capacité de correction limitée même oracle, pas gain.
- 405. [20261207_s3r_exotic_blockbeat](../../../results/experiments/20261207_s3r_exotic_blockbeat/REPORT.md): Rythmes réseau répétés par heure mais états journaliers peu nombreux, délai conventionnel non vintage ; groupement meilleur.
- 406. [20261207_s3r_exotic_blockclock](../../../results/experiments/20261207_s3r_exotic_blockclock/REPORT.md): Segmentation par six blocs observés, durée totale appariée quasi alias, fragments nuls après arrondi, support global vs ajusté distinct.
- 407. [20261207_s3r_exotic_bookstate](../../../results/experiments/20261207_s3r_exotic_bookstate/REPORT.md): Snapshot synthétique avant deltas ; état valide en syntaxe mais différent selon réception/horloge exchange, pas de gain directionnel ni vérité indépendante.
- 408. [20261207_s3r_exotic_breathmark](../../../results/experiments/20261207_s3r_exotic_breathmark/REPORT.md): Occupation/tenue/fréquence zones, rotation/inversion meilleurs ; fixture sinusoïdale dégénérée corrigée avant score.
- 409. [20261207_s3r_exotic_calendarfold](../../../results/experiments/20261207_s3r_exotic_calendarfold/REPORT.md): Bord civil du mois vs faux calendrier et sans calendrier, activation hors bord due termes communs ; pas expiration ni flux observé.
- 410. [20261207_s3r_exotic_camshaft](../../../results/experiments/20261207_s3r_exotic_camshaft/REPORT.md): Horloge nombre agrégé transactions, temps/volume quasi identiques, pas ordre individuel ; pas gain.
- 411. [20261207_s3r_exotic_carryclash](../../../results/experiments/20261207_s3r_exotic_carryclash/REPORT.md): Financement réglé Binance distinct de cible spot USD, signes séparés et retard, aucun gain. Historique non réutilisé.
- 412. [20261207_s3r_exotic_carrywedge](../../../results/experiments/20261207_s3r_exotic_carrywedge/REPORT.md): Différence financement BTC/ETH réglé après garde nominale, pas taux anticipé, pas gain. Binance historique non réutilisé.
- 413. [20261207_s3r_exotic_chordlens](../../../results/experiments/20261207_s3r_exotic_chordlens/REPORT.md): Moment temporel de l'aire corde, distinct de la nouvelle frontière par signe aire, Brier seul et contrôles similaires, pas gain.
- 414. [20261207_s3r_exotic_civilshift](../../../results/experiments/20261207_s3r_exotic_civilshift/REPORT.md): Heures civiles conventionnelles vs UTC fixe, ni calendrier boursier ni preuve d'effet ; hiver fixe meilleur.
- 415. [20261207_s3r_exotic_collidefix](../../../results/experiments/20261207_s3r_exotic_collidefix/REPORT.md): Éclatement de symbole conditionné à stabilité de résidu sur deux TRAIN, améliore bit retardé mais pas CUT ni éclatement universel.
- 416. [20261207_s3r_exotic_correctionport](../../../results/experiments/20261207_s3r_exotic_correctionport/REPORT.md): Pénalisation des corrections simultanées d'experts gelés, moyenne meilleure ; oracle couverture erreurs distinct de prévision, pas gain.
- 417. [20261207_s3r_exotic_cotfootnote](../../../results/experiments/20261207_s3r_exotic_cotfootnote/REPORT.md): CFTC dates de situation vs mise à jour édition, retards et exclusion avant réserve ; horodatage initial non établi, pas collecte.
- 418. [20261207_s3r_exotic_counterpoint](../../../results/experiments/20261207_s3r_exotic_counterpoint/REPORT.md): Flux retardé inter-marchés, fixture périodique remplacée avant calcul ; pas preuve d'avance intrahoraire ou amélioration.
- 419. [20261207_s3r_exotic_countervoice](../../../results/experiments/20261207_s3r_exotic_countervoice/REPORT.md): Information mutuelle/log rapport de chances prix/flux, marginales et retard plus forts, aucune attribution. Source Binance historique.
- 420. [20261207_s3r_exotic_crosscut](../../../results/experiments/20261207_s3r_exotic_crosscut/REPORT.md): Annulation de rendements opposés par plus petit module, fréquence/rotation témoins, pas gain.

## Patterns utiles

- COLLIDEFIX avait déjà filtré les éclatements de symboles par stabilité chronologique de l'effet, sans avantage sur éclatement universel. CORRECTIONPORT distingue oracle de réparations et routeur causal, BLINDSPOT capacité de corrections vs précision réelle.
- BLOCKCLOCK témoin durée totale identique presque équivalent ; BLOCKBEAT rappelle la pseudo-réplication d'états journaliers sur heures. CAMSHAFT nombre agrégé n'est pas séquence de transactions.
- CHORDLENS est un ancêtre du contenu lié à la corde : moment temporel de l'aire (pas notre frontière DYN ordonnée), Brier seulement. BREATHMARK fixture périodique corrigée avant score ; BENDTIME transfert sans réglage non concluant.
- BOOKSTATE montre que deux états syntaxiquement valables peuvent être différents selon réception/horloge d'échange : pas de reconstitution de l'information point-à-temps sans horodatage réel. COTFOOTNOTE et CIVILSHIFT séparent calendrier, édition, séance et réception. Ne pas relancer les mêmes acquisitions.
