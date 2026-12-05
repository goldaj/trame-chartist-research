# BTC/USD historique : première grammaire G0a face à CX1

**Verdict : un petit signal directionnel en horaire, pas une amélioration démontrée du prix ni un gain général.** On n'est plus à 69 % comme sur l'exemple synthétique construit. Sur le Bitcoin spot Bitstamp en 2020–2021, le meilleur résultat moyen de CX1-96 est **53,65 % en horaire avec l'objectif Huber + direction**, contre **51,90 %** pour G0a. La probabilité servie reste moins bien calibrée que le prior TRAIN selon le Brier skill, et la MAE prix ne baisse pas sur ce bras.

## Tous les scénarios de la grille prédictive S3.1A

Trois horizons, deux objectifs, deux largeurs, deux profondeurs, trois graines et 200 updates. Les quatre grammaires historiques sont rejouées sur les mêmes cas que CX1-32 et CX1-96 : **432 ajustements**, dont 288 références historiques et 144 challengers. Les 12 modèles par cellule partagent leurs observations ; ne pas compter leurs scores comme 12 échantillons indépendants. D1 : 2 876 TRAIN / 731 MONITOR ; H1 : 4 096 / 1 024 ; M1 : 4 096 / 1 024, échantillonnage à pas de 60 minutes dans les tronçons valides.

La BA pondère également hausse et baisse, hors vrais mouvements nuls. Les différences sont des **points de pourcentage**, pas des pourcentages relatifs. Le tableau prend la moyenne fixe de toute la grille, pas la meilleure graine.

| Horizon | Objectif | G0a première | G2 historique | CX1-32 | CX1-96 | Δ 96 − G0a | Δ 96 − G2 |
|---|---|---:|---:|---:|---:|---:|---:|
| Jour | Huber | 49,87 % | 51,38 % | 49,76 % | 50,83 % | +0,95 pt | −0,55 pt |
| Jour | Huber + direction | 50,24 % | 51,77 % | 50,74 % | 51,79 % | +1,55 pt | +0,02 pt |
| Heure | Huber | 51,20 % | 50,86 % | 51,76 % | 52,64 % | +1,44 pt | +1,78 pt |
| Heure | Huber + direction | 51,90 % | 52,15 % | 53,01 % | 53,65 % | +1,75 pt | +1,50 pt |
| Minute | Huber | 52,56 % | 51,63 % | 51,67 % | 51,68 % | −0,88 pt | +0,04 pt |
| Minute | Huber + direction | 52,11 % | 52,08 % | 52,02 % | 52,62 % | +0,52 pt | +0,54 pt |

Les écarts sont calculés avant arrondi. [Matrice complète](MATRIX.md) : G0b et G1, quatre couples largeur/profondeur par objectif, résultats par année et régimes de volatilité passée, amplitude réalisée, Brier, mono-classe et intervalles.

## Sens, prix et amplitude ne racontent pas la même chose

- **Horaire** : les gains directionnels face à G0a se retrouvent en 2020 et 2021 dans les deux objectifs. Huber donne +1,44 point avec intervalle descriptif de +0,05 à +2,79 ; Joint +1,75 avec intervalle de −0,24 à +3,68. Les intervalles ne sont pas ajustés pour les comparaisons multiples. En Joint, la MAE prix monte légèrement de 55,940 à 56,026 bps, alors que l'erreur d'amplitude baisse de 49,281 à 47,941. La persistance vaut 55,477 bps, Ridge continu 55,241 bps. En Joint, la plus forte BA moyenne de CX1-96 n'implique donc pas le meilleur prix.
- **Journalier** : en Joint, CX1-96 et G2 donnent presque la même BA (51,79 % et 51,77 %). G2 donne une meilleure MAE prix (280,997 bps contre 283,281 pour CX1-96) ; CX1 estime mieux l'amplitude (240,702 bps d'erreur contre 248,492 pour G2). G0a reste à 282,093 bps.
- **Minute** : Huber favorise G0a pour le sens ; Joint change le signe de l'écart, mais son intervalle inclut zéro. La persistance fait mieux en MAE prix (8,842 bps) que CX1-96 Joint (9,019).
- **Biais de classe** : en horaire Joint, CX1-96 ramène les modèles quasi monoclasse de 3/12 pour G0a à 0/12. En journalier Joint, de 8/12 à 0/12. G2 y est déjà à 1/12 et 0/12. Réduire ce biais n'est pas la même chose que calibrer des probabilités.

**Recommandation.** Si une nouvelle expérience doit être préenregistrée, prioriser H1 et comparer G0a, G2, CX1-32 et CX1-96 sur un segment réellement indépendant et encore autorisé. Choisir à l'avance le critère commun de sens, prix, amplitude et calibration, avec persistance et Ridge. Ne pas mettre M1 ni 192 champs en priorité sur la base de cette passe.

## Périmètre et preuves

- Les 20 rendements antérieurs sont identiques dans tous les bras ; CX1 est réadapté à ces 20 barres **close-only**, pas à l'historique de 79 barres de la qualification synthétique. Le réseau reprend le tronc historique ; la projection est élargie avec canaux nuls pour les témoins, de sorte que l'initialisation et le budget nominal restent appariés. Les canaux effectivement utiles diffèrent.
- Période d'évaluation réutilisée par le projet : **2020–2021, exploratoire**. Pas de score calculé avec des cibles 2022–2026. Aucune conclusion de rentabilité, aucun ordre, aucun backtest d'exécution ou portefeuille. Les anciens chiffres S3.1A 2022–2025 n'ont pas été soustraits à ces chiffres : le changement de période rendrait le delta ambigu.
- Les sources Bitstamp sont épinglées ; les fichiers horaires/minute sont contrôlés par taille et Git SHA-1 ; le D1 borné à 2021 est relu à son commit d'origine. Le [paquet de résultats](metrics.json.gz) donne les SHA256, toutes les mesures par fit et les empreintes des modèles et prédictions. Les prix bruts, poids et prédictions par observation ne sont pas republiés.
- [Protocole](../../../research/s3r_btc/PROTOCOL.md) · [Outils et commandes](../../../research/s3r_btc/README.md) · [Tests](tests.txt) · [Rejeu contrôlé](replay.txt) · [Empreintes gelées avant entraînement](prerun.sha256) · [Rapport historique S3.1A](../../../research/token_grammar/S3_1A_REAL_288_RESULTS_20261026.md).
