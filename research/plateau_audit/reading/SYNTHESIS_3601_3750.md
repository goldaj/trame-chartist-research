# TRAME · Lecture transversale des rapports 3601–3750

Corpus gelé au commit `9a36794b858a3a8cb605e88c2f3aa98447f4b132`. Cette synthèse ne compte ni les variantes comme validations indépendantes, ni les travaux de source comme expériences prédictives. Elle repose sur les 15 fiches : [3601–3610](0318.md) · [3611–3620](0319.md) · [3621–3630](0320.md) · [3631–3640](0321.md) · [3641–3650](0322.md) · [3651–3660](0323.md) · [3661–3670](0324.md) · [3671–3680](0325.md) · [3681–3690](0326.md) · [3691–3700](0327.md) · [3701–3710](0328.md) · [3711–3720](0329.md) · [3721–3730](0330.md) · [3731–3740](0331.md) · [3741–3750](0332.md). Réserve 2022–2026 fermée.

## 1. Le lieu où le modèle intervient ressemble davantage à un signal que la nouvelle forme

- **[3620](0319.md)** : sur le même masque, le témoin histogramme apporte +0,602 point contre TWIN (24 bonnes bascules, 13 mauvaises), tandis que le token plus élaboré perd 0,051 point par rapport à ce témoin (4 bonnes, 5 mauvaises). Ce n’est pas une preuve que l’histogramme gagne hors échantillon ; c’est une forte raison de ne pas attribuer le premier delta à la syntaxe.
- **[3618](0319.md)** : +0,671 point nominal avec masque journalier, mais le décalage calendaire de sept jours n’est pas clairement battu. Et **[3721](0330.md)** montre le risque inverse : rectifier une seule date TRAIN fait passer la BA de 62,143 % à 58,571 %, puis à 55,000 % sans la semaine en question ; TWIN = 56,429 % sur le lot. Des signes de gain qui dépendent d’une seule grappe ne valent pas une percée.
- **[3610](0318.md)** : le chevauchement crée déjà une fréquence observée de 10 % au lag 2 pour un témoin iid, contre 0,9145 % marginal. Un décodeur ne doit pas recevoir le crédit d’une dépendance créée par les fenêtres elles-mêmes.

**Contrôle à généraliser.** Comparer dans l’ordre : repère figé → même masque en remplaçant le contenu → même durée et histogramme → contenu chronologique exact. Publier les bonnes/mauvaises bascules et leur répartition par semaine et par classe. Une probabilité mieux calibrée n’implique pas que la décision se soit améliorée.

## 2. Deux sources peuvent fournir deux copies, ou deux variantes d’une convention

- **[3608](0318.md)** : les niveaux S&P 500 diffèrent selon archive, mais le signe et les tokens à ±0,1 % concordent exactement. **[3691–3697](0327.md)** : une série bien couverte ne crée pas une information indépendante, concaténation contre somme/différence orthonormale peut produire les mêmes probabilités ; le bloc BTC–ETH ne bat pas TWIN (50,931 % contre 56,473 % sur 729 jours).
- **[3741](0332.md)** : deux tableaux concordent mais le second cite le premier ; aucune nouvelle observation originale. **[3750](0332.md)** : le facteur stable des extrêmes GBTC confirme un usage relatif, pas la fiabilité de chaque clôture. Un changement d’indice entre régimes déplace de 2 points la décote publiée pour le même mois, sans changement du prix.
- **Contre-exemple utile à « tout est redondant » : [3745 et 3747](0332.md)**. Thanksgiving 2020, fixe inchangé mais variable +31 pb : la seule courbe du fixe ne voit même pas le mouvement. À fin 2020 une baisse du taux peut coexister avec une hausse des frais. C’est une différence économique réelle ; avec des millésimes encore partiels, ce n’est pas une amélioration BTC démontrée.

**Contrôle à généraliser.** Documenter producteur, définition, unité et régime, puis comparer les **erreurs exclusives** hors union des bras qui voient déjà la même chose. Ne pas traiter la réplication de la même fenêtre à deux endroits comme une validation temporelle.

## 3. Une date dans une archive ne démontre pas la disponibilité historique

- **[3651](0323.md)** : 631 origines quotidiennes répétant un état ne créent pas 631 enchères distinctes (22 en TRAIN). **[3654](0323.md)** : 15 dates manquantes retirent 329/731 origines quand la fenêtre exige 31 jours complets. Les absences changent mécaniquement la cohorte.
- **[3725 et 3730](0330.md)** : conserver les trois horloges DTCC et le fuseau ; les 192 minutes avant publication ERCOT créent trois origines horaires fictives. **[3731–3734](0331.md)** : SVG daté ne donne pas les dates de chaque point ; édition corrigée du H.8 n’est pas originale ; le mercredi mesuré n’est pas le jeudi publié.
- **[3742, 3745 et 3747](0332.md)** : la date du communiqué PMMS corrige 24 origines possibles ; un calendrier fixe jeudi rate Thanksgiving ; le décalage de Noël n’est pas le même pour PMMS et H.8. **[3748–3749](0332.md)** : distinguer valorisation, publication sponsor et dépôt SEC ; ne jamais déduire une absence d’activité d’un HTTP 403, ni assimiler volume short déclaré à positions.

**Minimum avant jointure.** Étiquette de référence ; temps de publication soutenu par original ; réception si mesurée ; décision en l’absence de preuve ; famille/régime d’unités. Pour le H+1 sans réception attestée, un délai conservateur est une hypothèse opérationnelle à tester explicitement et non une observation.

## Ce que ces 150 lectures changent dans le prochain test

| Étape | Critère de passage |
|---|---|
| Vérifier le support avant d’apprendre | Compter les dates indépendantes et les origines utilisables. Si le plafond en corrigeant parfaitement le minimum d’erreurs nécessaires reste sous 60 %, la piste reste un test de mécanisme. |
| Vérifier la nature de la nouveauté | Même calendrier, mêmes données et même disponibilité ; le bras doit changer autre chose que la présence, la fréquence ou le seuil de décision. Montrer la couverture d’erreurs supplémentaire, par classe. |
| Vérifier la stabilité | Geler tête et seuil sur TRAIN ; contrôle décalé, suppression d’une grappe, repli sur toute la cohorte. [3643–3644](0322.md) rappellent que 60,12 % ZEC ne se réplique pas (50,74 %) et que son oracle ne mène pas BTC à l’objectif. |
| Ne parler de résultat que si c’en est un | Séparer structure, potentiel avec arbitre parfait, gain exploratoire apparié et confirmation indépendante. Pas de nouveau candidat confirmé à 60 % dans ce lot. |

L’angle prioritaire reste une source réellement différente et assez large à H+1, et des marqueurs de **correction** fiables hors période à J+1. Une anomalie structurale mérite parfois un contrôle dédié ; elle ne mérite pas automatiquement un nouvel entraînement.