# TRAME S3-R : quel langage pour prédire la courbe ?

Note de discussion · 5 décembre 2026 · [Dépôt relu au commit 054aca3](https://github.com/goldaj/trame-chartist-research/blob/054aca310bb4fc8763539d6e6c0db15054029640/README.md)

## Mon choix

**Je testerais d’abord deux langues opposées sur la même cible : P1, des fragments de courbe à durée fixe, et E1, un alphabet d’événements à durée variable.** J’ajouterais F1, un encodage simple signe/amplitude, comme témoin ordinal. On répond ainsi à une question plus utile que « combien de bins ? » : faut-il préserver la forme locale, ou changer l’horloge de la séquence ? Les deux ne doivent pas être combinés avant d’avoir mesuré leur contribution séparée.

**Le prochain token à optimiser doit avoir un sens commun.** Dans le test principal, c’est le token de rendement à un horizon physique fixé, par exemple la prochaine clôture H1. Un modèle peut apprendre, en plus, le prochain mot de sa propre grammaire. Ce résultat secondaire ne doit pas servir à départager des grammaires dont les mots, la fréquence d’émission et la difficulté diffèrent.

## Ce que TRAME a déjà appris

- **La prochaine étape est bien S3-R / SCI-00.** Le [plan de reprise](https://github.com/goldaj/trame-chartist-research/blob/054aca310bb4fc8763539d6e6c0db15054029640/research/token_grammar/NEXT_RESEARCH_CYCLE.md) demande de repartir de la segmentation, de l’alphabet, de la syntaxe et du décodage. Patches, bougies, événements, codebooks et multi-échelles étaient déjà au backlog. La nouveauté de cette note est dans les codecs précis, les expériences séparant leurs mécanismes et le contrat de comparaison, pas dans les noms des familles.
- **L’ordre aide parfois l’entraînement, pas nécessairement la prévision.** Dans [S3.1B](https://github.com/goldaj/trame-chartist-research/blob/054aca310bb4fc8763539d6e6c0db15054029640/research/token_grammar/S3_1B_REAL_432_RESULTS_20261026.md), pour le cas H1 Joint G2, aucune des 12 initialisations ordonnées ni des 12 décodées n’est monoclasse, contre 11 sur 12 avec initialisation aléatoire. [S3.1C](https://github.com/goldaj/trame-chartist-research/blob/054aca310bb4fc8763539d6e6c0db15054029640/research/token_grammar/S3_1C_REAL_81_RESULTS_20261026.md) montre qu’entraîner plus longtemps résorbe certains collapses H1/M1, pas systématiquement D1. Cela justifie F1 comme témoin sérieux.
- **Ne pas confondre prix moins erroné et mouvement mieux prévu.** Dans [S3.1G](https://github.com/goldaj/trame-chartist-research/blob/054aca310bb4fc8763539d6e6c0db15054029640/research/token_grammar/S3_1G_REAL_108_RESULTS_20261026.md), la balanced accuracy HARD vaut 52,24 / 51,93 / 53,02 % en D1/H1/M1 toutes origines ; sur la sélection q90, 50,00 / 50,39 / 52,50 %, avec 7,3 / 11,2 / 4,3 % de couverture. Neuf modèles, 108 scores dépendants. SOFT peut réduire le MAE prix en revenant vers zéro, sans mieux restituer l’amplitude ; la BA est identique à HARD par construction. Aucun avantage robuste n’est démontré.

## Périmètre du travail

Revue du dépôt et des publications, puis trois vérifications synthétiques de mécanisme sur mon poste. Aucun entraînement de marché, aucune mesure sur données du holdout, aucun changement de GitHub. Ce document est une proposition R1 avec premiers tests R2 ; il ne valide ni une représentation sur BTC, ni un protocole confirmatoire.

---

# 1. Encoder la courbe sans changer d’horloge

## F1 · Signe, amplitude grossière, correction fine

**Encodage.** Pour chaque bougie clôturée, calculer le rendement logarithmique et le rapporter à une échelle passée, bornée par un plancher et connue avant ce rendement. Représenter le signe, puis une amplitude en plages ordonnées, avec un résidu optionnel et deux classes de débordement. Exemple : [MOVE, UP, MAG2, RES−]. Ne pas utiliser la valeur exacte du résidu du mouvement futur pour la tête commune au moment de la prédiction. Conserver l’échelle passée de façon identique pour tous les bras afin de décoder en points de base (bps).

**Pourquoi ça pourrait aider.** Les mouvements rares gardent leur signe sans exiger une classe indépendante pour chaque couple signe/amplitude. Les erreurs proches sont moins pénalisées avec une perte ordinale. On peut comparer signe × amplitude séparés à une vraie factorisation conditionnelle p(amplitude | signe), qui évite l’hypothèse d’indépendance.

**Risques et test.** Une séquence de champs est plus longue ; deviner MAG après avoir reçu le vrai signe n’est pas deviner le mouvement entier. Entraîner et mesurer aussi une tête commune, et dérouler tous les champs en inférence pour le score natif. Comparer à G2, puis F1 sans résidu et avec résidu, à contexte physique et calcul suivis. Rejeter si le gain de perte vient seulement du découpage en sous-tokens, ou si les queues sont écrasées. Référence : [Chronos](https://arxiv.org/abs/2403.07815), mise à l’échelle et quantification, sans preuve particulière pour TRAME.

## P1 · Fragments de courbe : forme et déplacement séparés

**Encodage.** Deux versions initiales, par exemple 4 et 16 bougies closes ; le nombre est une proposition, pas un optimum. Dans chaque patch, garder déplacement net, excursion haute et basse par rapport à l’origine et premier contraste signé entre les deux moitiés. Version continue d’abord, puis quantification ordonnée de chaque champ. Ajouter les dernières bougies non agrégées à chaque origine pour que le dernier patch incomplet ne disparaisse pas et ne lise jamais au-delà de t.

**Pourquoi ça pourrait aider.** Les chemins « +2 puis −2 » et « 0 puis 0 » finissent au même niveau, mais signalent une activité différente. Le patch compact permet de revoir plus de temps ; le contraste conserve une partie de l’ordre sans exiger une classe pour chaque chemin.

**Risques et test.** Un patch masque des renversements, crée un effet de phase, et ajoute du retard si l’on néglige la fin incomplète. Faire deux comparaisons séparées : même historique en heures, puis même budget de tokens/calcul avec comparaison au témoin à chaque budget. Ablation net seul → net + excursions → net + ordre. Rejeter si le gain ne tient qu’à un alignement particulier ou à l’accès à plus d’heures. [PatchTST](https://arxiv.org/abs/2211.14730) montre l’intérêt d’un patch continu ; ce n’est ni un alphabet discret prêt à l’emploi ni une validation BTC.

---

# 2. Changer les frontières ou la syntaxe

## E1 · Deux horloges : événements et bougies

**Encodage.** À chaque clôture, mettre à jour un état (dernier extrême, âge, distance au seuil). Émettre un événement seulement quand un seuil de retournement est franchi, avec son heure de confirmation et sa durée depuis l’événement précédent. Fixer le seuil ex ante, par exemple en unités de volatilité passée figées au début du segment. Garder aux origines sans événement un état de progression et une marque d’attente ; distinguer explicitement absence d’événement et donnée manquante. Commencer sur les clôtures : un OHLC ne révèle pas l’ordre des extrêmes intrabougie.

**Pourquoi ça pourrait aider.** Les longues zones calmes consomment moins de contexte ; la durée, la distance au seuil et le dépassement décrivent le rythme en plus de la forme. Un modèle séparé de temps d’attente permet de demander « quel événement, quand ? », pas seulement « à la suite de quel événement ? ».

**Risques et test.** UP/DOWN alternent par construction dans une grammaire de retournement. La classe NO_EVENT peut aussi rendre l’accuracy artificiellement forte. Interdire les sommets antidatés, comparer un automate naïf et un modèle de durée train-only, puis tester le rendement futur aux mêmes origines physiques que F1/P1, y compris les périodes calmes. Si le score événementiel progresse seul, E1 n’a pas rempli l’objectif de TRAME. [Glattfelder et Olsen, temps intrinsèque](https://arxiv.org/abs/2406.07354).

## REL1 · Langage de relations, pas dictionnaire de figures

**Encodage.** Construire une petite grammaire de primitives à date de disponibilité explicite : niveau estimé sur le passé, approche, franchissement, retour, confirmation ou expiration. Exemple : [LEVEL_PRIOR, APPROACH, CROSS, RETEST_PENDING] ; [RETEST_CONFIRMED] ne peut apparaître qu’à la bougie qui le confirme. Encoder distance, âge et durée séparément. Le texte « retour vers un ancien niveau » est une vue de ce même état, pas un nouvel indicateur.

**Pourquoi ça pourrait aider.** L’objet est la relation entre mouvements. Une fois la syntaxe apprise, un motif comparable peut s’exprimer à plusieurs échelles et garder le contexte d’une tentative avortée au lieu de ne retenir que les figures réussies.

**Risques et test.** Vocabulaire rare, conventions chartistes arbitraires, bons scores artificiels sur les mots obligatoires. Fournir exactement les mêmes attributs numériques à un témoin sans syntaxe ; ajouter un témoin ordre des primitives perturbé, et un automate apprenant uniquement les transitions autorisées. Vérifier préfixes, délais, expiration, collisions et faux positifs sur marche sans signal. Si les permutations gardent le score commun, la syntaxe n’a pas montré d’apport. C’est une piste originale de conception pour S3-R, non un gain démontré.

---

# 3. Apprendre un alphabet ou organiser plusieurs échelles

## V1 · Codebook appris avec résidu explicite

**Encodage.** Partir des mêmes patches clos que P1. Ajuster sur TRAIN un petit dictionnaire de formes, d’abord par clustering, puis si utile par quantification vectorielle ou scalaire finie. Le token donne le prototype ; un canal séparé conserve le déplacement net et un résidu. Une variante tardive peut apprendre un code orienté prévision via une perte auxiliaire calculée sur les seules cibles de TRAIN, sans construire un token d’entrée à partir du futur.

**Pourquoi ça pourrait aider.** Le modèle découvre des formes hors du lexique humain ; le résidu empêche une bougie exceptionnelle d’être ramenée intégralement vers un prototype banal. La comparaison P1/V1 peut isoler la différence « dictionnaire appris contre primitives choisies » à taille de patch égale.

**Risques et test.** Des codes inutilisés ou massifs peuvent masquer une mauvaise séparation ; un bon reconstructeur peut ignorer la seule dimension prédictive. Geler codebook, échelle et décodage après TRAIN, contrôler couverture active, entropie d’usage, signe perdu, extrêmes et dérive temporelle. Comparer continu, clustering, puis VQ/FSQ à débit voisin ; garder V1 seulement si la tête commune fait mieux et que l’usage ne s’effondre pas. [TOTEM](https://arxiv.org/abs/2402.16412) motive le codebook de séries ; [FSQ](https://arxiv.org/abs/2309.15505) motive une alternative simple, avec résultats originaux en vision et transfert à vérifier.

## HIER1 · Grossier puis détail, sans recopier la même courbe

**Encodage.** Créer des blocs dyadiques clos (2, 4, 8 bougies, etc.) : somme grossière plus contraste entre moitiés, puis résidus à l’échelle fine. Comparer une variante avec seulement blocs clos et une variante à laquelle s’ajoute un état partiel causal clairement marqué. À une origine intrahoraire, aucune clôture H1 ou D1 qui n’existe pas encore.

**Pourquoi ça pourrait aider.** Une composante lente et des écarts rapides occupent des rôles différents. C’est plus économe que répéter la même information sous forme de trois suites de closes et permet d’interroger séparément le mouvement local et le contexte.

**Risques et test.** Bord de fenêtre, phases, dépendance mécanique entre niveaux, possibilité de doubler le poids d’un rendement. Tester la reconstruction par agrégation des rendements logarithmiques, puis l’ablation du canal lent à même historique. Comparer à une concaténation simple et à un témoin continu avec les mêmes échelles. Des marges probabilistes prévues séparément ne garantissent pas des trajectoires cohérentes ; ne pas sommer des quantiles comme des rendements. [Chronos-2](https://www.amazon.science/blog/introducing-chronos-2-from-univariate-to-universal-forecasting) illustre patches et covariables, non une preuve pour ce codec.

---

# 4. Ajouter des éléments de bougie ou du langage naturel

## B1 · Bougie structurée : enrichissement, pas victoire du tokenizer

**Encodage.** Représenter clôture relative, corps signé, mèches haute/basse, range, gap, volume facultatif et indicateur de donnée manquante. Utiliser des contraintes de signe et de géométrie ; ne pas doubler une statistique déterministe sans le consigner. Comparer sur une première expérience de même granularité et même source.

**Pourquoi ça pourrait aider.** Deux bougies à même rendement de clôture n’ont pas la même excursion ni le même profil d’activité. La représentation explicite fait ressortir des interactions que le close efface.

**Risques et test.** OHLC ne donne pas l’ordre high/low ; volume et gaps sont sensibles au flux et à la place de cotation. Faire un plan à quatre bras : close brut / close tokenisé / OHLCV brut / OHLCV tokenisé. Un gain OHLCV brut face au close brut est un gain d’information, pas un gain du tokenizer. Comparer ensuite les deux vues OHLCV ensemble. Contrôle adversarial : inverser l’ordre intrabougie sans changer OHLC ; aucun candidat OHLC ne doit deviner cet ordre.

## L1 · Langage de la courbe et langage venu de l’extérieur

**L1a, même information.** Sérialiser d’abord l’état chartiste dans un vocabulaire contrôlé, avec champs séparés pour les nombres et leur unité. Exemple : [CURVE_H1, RANGE, AGE_6, WIDTH_2, CROSS_UP_PENDING]. Variante en français : « Au-dessus de la borne connue ; franchissement non confirmé ». Si les deux viennent des mêmes nombres, la phrase ne crée pas d’information. Elle peut aider par son biais d’apprentissage, ou faire perdre de la précision. Comparer DSL, nombres d’origine et paraphrases sur les mêmes observations ; tester qu’un nombre écrit autrement n’affecte pas le sens. Pas de LLM préentraîné dans le premier test de représentation : son savoir appris serait une autre variable.

**L1b, information réellement nouvelle.** Pour un événement externe, stocker type, entité, valeur typée, heure publiée, première observation, arrivée dans le flux et version. À t, n’admettre que la version alors visible. Commencer par faits structurés non ambigus ; tester mots/sous-mots seulement ensuite, dans un canal distinct, avec marqueurs TEXT, CURVE et QUERY_H. Préserver négation, statut annoncé/confirmé et NA. Ne pas traiter une révision, un résumé rétrospectif ou une donnée future inconnue comme une entrée connue.

**Pourquoi / risques / test.** Le texte exogène pourrait aider sur quelques événements, ou simplement identifier l’heure, l’éditeur et la volatilité déjà visible. Exiger les bras prix seul, prix + horodatage/source, prix + événement structuré, puis prix + texte. Contrôles : retard injecté, permutation conditionnelle au calendrier, suppression des nombres, source/entité masquées. Ne pas optimiser la perplexité des mots d’actualité comme substitut au rendement. Sans corpus point-in-time et droits d’usage vérifiables, reporter L1b. [Time-MMD, NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2024/file/8e7768122f3eeec6d77cd2b424b72413-Paper-Datasets_and_Benchmarks_Track.pdf) est une référence de construction multimodale, pas un corpus validé pour ce protocole.

---

# 5. Les tests qui changent la façon de mesurer

## Trois vérifications synthétiques effectuées

**Événements : 100 % peut vouloir dire zéro signal utile.** Sur 64 marches indépendantes de 4 096 pas symétriques (graine 1703, seuil 3), 21 776 transitions de retournement alternent toutes. Prédire le prochain signe d’événement par l’opposé du précédent donne **100 %**. À l’horloge des bougies, cette même règle donne **50,05 %** sur les origines après le premier événement ; toujours prédire hausse donne **50,03 %** sur l’ensemble des origines. Une confiance forcée à 0 ou 1 donne un Brier de **0,4995**, contre **0,25** pour la probabilité fixe 50 % sur les mêmes cas après événement. L’intervalle entre deux confirmations est de 9 bougies en médiane et de 24 au 90e percentile. Les 640 contrôles de troncature ou de suffixe perturbé n’ont modifié aucun événement déjà observable.

**Forme : des encodages différents effacent des choses différentes.** Les fragments [+2, −2] et [0, 0] ont le même déplacement, mais un descripteur d’excursions les sépare. Les chemins [0, +2, −2, 0] et [0, −2, +2, 0] ont exactement le même OHLC ; seule une donnée de fréquence supérieure peut départager leur ordre.

**Texte : le timestamp de publication ne suffit pas.** Un document fictif publié à t=1 mais reçu à t=5 ne doit pas être visible à t=4. Le filtre sur la date de publication seule le laisse passer ; le filtre incluant l’arrivée l’exclut. Les vérifications sont des tests de qualification sur des exemples construits, pas des résultats financiers ni un classement empirique des codecs.

## Contrat commun proposé : prédire la même variable

1. **Définir l’origine et la cible.** Une origine à clôture disponible et un horizon physique h figé. Cible commune : rendement log entre t et t+h, converti en bps. En première campagne éventuelle, prendre un horizon H1 cohérent avec les témoins TRAME, sans mélanger D1/H1/M1. Ne changer h ni l’univers de cas pour favoriser un candidat.
2. **Faire un alphabet de sortie commun.** Apprendre les coupures sur TRAIN seulement et réserver des cases centrales et de queue explicites. Le modèle reçoit le flux natif jusqu’à t et une requête d’horizon. Il produit les probabilités des mêmes cases de rendement, y compris l’incertitude. Score principal : log-loss en bits par origine appariée, avec le score probabiliste ordinal en contrôle. Standardiser le regroupement des sous-tokens par prédiction, pas par champ facile.
3. **Vérifier la prévision qu’on utiliserait.** Brier et calibration de la probabilité réellement servie de hausse, BA en diagnostic, CRPS en bps pour une distribution décodée selon la même règle ajustée sur TRAIN, MAE du prix et de l’amplitude séparés contre persistance. Vérifier les queues, le biais de signe et le ratio amplitude prévue/réalisée. Comparer l’abstention sur couverture et mêmes cas ; pas de victoire par simple contraction vers zéro. [Gneiting et Raftery, scores probabilistes propres](https://doi.org/10.1198/016214506000001437).

---

# 6. Le plan pour décider, sans refaire les erreurs de S3

## Tour A : qualification locale des codecs

Écrire pour chaque candidat encodeur, décodeur, granularité, horodatage de disponibilité et description de ce qui est volontairement perdu. Avant tout score réel : masquage du futur, suffixes adversariaux, démarrage froid, valeurs extrêmes, données plates, trous, durées et franchissements de frontières. Mesurer erreur de reconstruction, perte de signe ou d’amplitude, nombre de tokens par heure (médiane et p95), latence et taux de débordement. Tester le round-trip exact seulement pour les canaux déclarés sans perte. Échec de causalité = exclusion, quelle que soit la qualité apparente.

## Tour B : mini-matrice exploratoire à préenregistrer

- **Bras de départ :** persistance, prior directionnel et distribution empirique, Ridge ou autre témoin linéaire simple, continu close-only, références historiques obtenues sur le même panel, puis F1 / P1 / E1. Commencer avec un même petit modèle et une même tête de sortie ; différer V1, HIER1, REL1, B1 et L1b jusqu’à pouvoir expliquer ce qu’ils ajoutent.
- **Apparier avant d’entraîner :** mêmes origines, même information, même cible, répartition temporelle, graines et budget d’ajustement. Isoler « même historique physique » de « même nombre de tokens ou même calcul ». Compter coût de tokenisation, paramètres, durée et mémoire ; ne pas créditer la grammaire d’un gain d’architecture.
- **Geler la sélection :** phases historiques 2020–2021 déjà réutilisées, 2022–2025 non utilisables pour sélectionner les variantes conformément au dépôt, holdout 2026 gelé. Choisir à l’avance TRAIN, exploration et période indépendante autorisée. En M1, vérifier effet du stride, des plafonds d’échantillonnage et des régimes avant de tirer des conclusions. Écarter les cibles chevauchant une frontière, et vérifier les heures réellement disponibles des données.
- **Comparer des différences appariées :** intervalles par blocs temporels, sensibilité à leur taille, dispersion par période/graines et correction des comparaisons multiples. Ne pas transformer fenêtres et graines corrélées en observations indépendantes. Fixer avant observation un seuil de gain utile, le coût maximum et le niveau de dégradation toléré sur signe, amplitude et queues. Si le score commun ne progresse pas de façon robuste, conserver le résultat négatif et ne pas augmenter la taille du modèle.

## Décisions à prendre ensemble

**Ma proposition :** H1 et close-only pour le premier tour ; F1 / P1 / E1 pour le cœur du comparatif ; OHLCV puis texte externe comme deux expériences séparées. Le meilleur premier challenger est **P1**, parce qu’il conserve certaines formes sans déplacer la cible dans le temps. **E1** est le challenger le plus différent, donc le plus informatif si le gain subsiste à horloge fixe. **F1** indique si cette sophistication vaut mieux qu’une meilleure conservation de l’ordre et de l’amplitude.

Quatre choix à verrouiller : **horizon et origine ; information commune ; score principal et garde-fous ; budget et règles d’arrêt.** Une fois ces quatre choix fixés, la question ne sera plus « quel langage fait les phrases les plus faciles ? », mais « lequel améliore la distribution du prochain mouvement sans tricher sur le temps ni perdre son amplitude ? ».

---

# Annexe. Deux hypothèses de rupture à garder en réserve

## PST1 · Regrouper les passés qui ont des futurs semblables

**Encodage.** À partir de vecteurs d’historiques, apprendre sur TRAIN des estimations hors pli de la distribution du rendement futur. Les plis doivent être chronologiques, avec séparation des cibles recouvrantes. Regrouper les distributions proches, puis apprendre à encoder le prochain historique disponible en un identifiant d’état, à partir de son passé seul. Geler les deux étapes avant toute évaluation. L’état dit « contextes aux suites comparables », non « courbes visuellement semblables ».

**Avantage possible.** Deux formes de prix qui se ressemblent mais débouchent sur des distributions différentes peuvent être séparées. Inversement, des formes différentes mais prédictivement équivalentes peuvent partager un token. C’est une distinction de fond avec un codebook optimisé pour reconstruire les courbes.

**Risque et test.** Forte sensibilité à l’estimation de densité, à la non-stationnarité et à la fuite de cible. À vocabulaire égal, comparer au clustering de géométrie V1, à la tête commune directe et au meilleur modèle continu. Fabriquer un témoin positif à états cachés connus et un témoin IID : une « découverte » d’états prédictifs sur le bruit invalide la méthode. Cette proposition s’inspire des [états prédictifs de Shalizi et Crutchfield](https://arxiv.org/abs/nlin/0006025) ; le papier ne valide pas ce codec financier.

## I1 · Tokeniser la surprise plutôt que le rendement brut

**Encodage.** Avant chaque bougie, calculer une prévision causale simple b à partir du passé. Quand la bougie arrive, tokeniser son écart à b, avec signe et amplitude. Garder b et l’échelle passée disponibles au décodeur ; à l’horizon h, prévoir la distribution de correction à la prévision connue à t et ramener le score au rendement total. Sur TRAIN, produire les résidus en marche avant, pas avec un modèle ajusté sur la série complète.

**Avantage possible.** La mémoire du modèle sert à décrire ce que le témoin simple ne sait pas déjà prévoir. Les surprises gardent une échelle interprétable et l’effet propre de la seconde couche devient falsifiable.

**Risque et test.** Le témoin peut ôter un signal utile ou imposer un mauvais centre ; la calibration de la correction peut se dégrader dans les queues. Apparier b seul, historique brut et historique d’innovations. Sur un simulateur dont b est correct, la correction ne doit rien gagner ; sur un autre où b ignore une non-linéarité connue, elle doit pouvoir la récupérer. Voir les [diagnostics de résidus de prévision](https://otexts.com/fpp3/diagnostics.html). Tester après le premier comparatif, pas à la place du témoin simple.

## Pourquoi même « bits par bougie » ne suffit pas

Sur une suite IID de signes équiprobables, un codec constant vaut 0 bit natif par bougie, un codec signe vaut 1 bit par bougie et un codec par paires vaut 2 bits par paire, donc 1 par bougie. Pourtant, dans les trois cas, la meilleure prévision du signe suivant reste 50 %, soit Brier 0,25 et log-loss 1 bit sur la cible commune. Reporter la perte native **par rapport à un témoin connaissant la grammaire**, sans l’utiliser pour classer les codecs : le verdict reste celui du mouvement à l’horizon physique fixé.

---

# 7. CX1 · Un seul token, un maximum de contexte

Hypothèse proposée par le propriétaire · Ajout au dossier S3-R du 5 décembre 2026

**L’idée.** À chaque clôture, émettre **un seul token temporel riche**, qui décrit l’état de la courbe sous beaucoup d’angles simultanément. Pas un mini-texte de vingt tokens ni un simple bin haussier/baissier : un objet structuré, regroupé en **un vecteur donné au modèle temporel**. Le modèle lit une suite d’états complets et peut apprendre que la même forme ne signifie pas la même chose selon l’échelle, la volatilité, l’endroit où elle se produit et ce qui l’a précédée.

**Exemple fictif, à une clôture H1.** Dernière bougie : hausse faible, longue mèche haute. Chemin récent : impulsion puis retour. À 24 h : latéral, volatilité en baisse. Position : proche d’un ancien sommet déjà connu. Événement : tentative de cassure, non confirmée. Participation : volume relativement élevé si observable. Qualité : aucune bougie manquante. Ensemble, ces champs forment **un seul CX1 à l’instant t**. Aucune clôture ou confirmation suivante n’y figure.

## Le catalogue : chercher la diversité avant de chercher les bons champs

- **Géométrie de la bougie.** Corps signé, mèches, range, gap, position du close dans le range, corps/range, signe et taille de la bougie précédente.
- **Trajectoire récente.** Rendements, pentes, accélération, succession de hausses/baisses, déplacement net par rapport au chemin parcouru, aller-retour, ordre des excursions connu.
- **Position dans la structure.** Distances signées aux extrema déjà observables, à une moyenne ou à un canal local ; percentile de position, temps depuis un extrême, drawdown et rebond depuis le creux.
- **Risque et dispersion.** Volatilité réalisée, dispersion robuste, volatilités des hausses et baisses, amplitude des queues, compression ou expansion, ratio entre échelles.
- **Séquences et motifs.** Part de bougies montantes, longueur des séries, contraste entre première et seconde moitié d’un patch, régularité des retournements, motif signé sur les fenêtres closes.
- **Événements et état du mouvement.** Niveau approché, franchissement, retest en attente ou confirmé, âge depuis le dernier signal, distance au seuil et état d’un segment encore ouvert, sans le faire passer pour terminé.
- **Contexte multirésolution.** Court, moyen et long ; accord ou conflit entre les horizons. Une agrégation non close existe seulement comme état partiel marqué, jamais comme clôture observée.
- **Participation, horloge et qualité.** Si le flux les fournit : volume relatif et interaction prix–volume. Dans des groupes séparés : calendrier disponible, âge du dernier point, données manquantes, période de chauffe et couverture de chaque fenêtre.

**Convention de départ, à discuter avant les essais.** En H1, des familles courtes (1/3/6 barres), intermédiaires (12/24) et longues (72), sans décliner chaque indicateur à chaque fenêtre par réflexe. Construire d’abord un catalogue large puis des sous-ensembles emboîtés, par exemple 32 / 96 / 192 champs, avec liste et budget déclarés avant de voir les scores. Ces tailles sont des hypothèses de travail. La devise, les annonces et les autres actifs ne sont pas inclus dans le bras « contexte de la courbe » : ils posent une autre question.

---

# 7.1 Fusionner les champs sans perdre le signal

## Une seule position temporelle, pas un identifiant par combinaison

**Je testerais d’abord une projection continue.** Normaliser chaque groupe, fournir un masque de disponibilité et son âge si utile, puis fusionner les groupes dans un vecteur de largeur fixe. Garder le dernier déplacement et son échelle dans un canal direct pour ne pas effacer l’amplitude. Une largeur de 128 ou 256 dimensions est une proposition à budgéter. Le modèle reçoit une seule position par clôture ; le coût de la fusion reste compté.

**Comparateur : un vecteur plat.** À champs identiques, comparer projection directe, fusion par groupes, puis poids de groupe variables selon l’état. Le modèle pourrait privilégier la position près d’un niveau et la volatilité dans un choc. Les poids appris ne prouvent pas l’apport : il faut une suppression ou une perturbation contrôlée. Le [Temporal Fusion Transformer](https://arxiv.org/abs/1912.09363) est un précédent pour la sélection conditionnelle de variables, pas une validation de CX1.

**Si on veut un symbole discret.** Tester des codes par groupes, fusionnés en une seule position, ou un codebook de prototypes avec résidu. Éviter un identifiant par combinaison : 20 champs à 8 modalités donnent 8 puissance 20 combinaisons possibles. Des états quasi uniques seraient impossibles à apprendre. Comparer à coût mesuré et vérifier que les extrêmes restent représentés.

## Que veut dire « prédire le prochain CX1 » ?

**Sortie principale :** la distribution du rendement à la prochaine clôture H1, comme pour les autres candidats. **Sortie de recherche :** si on génère le prochain état complet, prévoir les primitives réellement nouvelles de la bougie, puis recalculer les autres champs depuis le préfixe et la bougie proposée. Si les primitives sont prédites successivement, en inférence chacune dépend des précédentes prédites, jamais de leur valeur future réelle. Contrôler la cohérence OHLC.

Une moyenne glissante de 24 valeurs transporte déjà 23 observations connues. Bien la prédire n’équivaut pas à prédire la bougie inconnue. Évaluer les composantes nouvelles à part, pour ne pas noyer la perte sur le rendement sous des dizaines de champs faciles à recopier.

## Ce qui peut mal se passer

Plus de champs peut amplifier les doublons, apprendre l’identité d’un régime historique ou ajuster le bruit. Une projection étroite peut étouffer les champs rares ; une projection large peut gagner grâce à ses paramètres. Tester le masquage par groupe, les pannes et les extrêmes. Normaliser sur TRAIN ou sur le passé disponible, ne jamais réviser un ancien token avec le futur. Distinguer « zéro mesuré » de « donnée manquante ».

---

# 7.2 L’expérience qui départagera la richesse et l’empilement

**Prédiction de l’hypothèse.** À fenêtre brute et capacité contrôlées, CX1-large doit mieux prévoir la distribution du prochain rendement que CX1-compact, le flux brut et un témoin aux mêmes champs mais sans fusion structurée. Le gain doit survivre hors des périodes qui ont servi à choisir les champs. S’il n’existe que parce que CX1 voit 72 heures et que le témoin n’en voit que 24, le résultat ne tranche pas.

## Comparatif proposé, pas encore lancé

1. **Même matière première.** Fixer à l’avance une fenêtre et un historique maximal identiques pour tous les bras, calculer cet historique effectif jusque dans les champs longs des tokens les plus anciens. Commencer en H1 close-only : flux brut et F1 ; CX1-32/96/192 dérivés des mêmes closes. En seconde étape seulement, refaire le plan avec les mêmes OHLCV pour les témoins et CX1. Ne pas confondre ajout de données et gain d’encodage.
2. **Même richesse sur le papier.** Comparer CX1-large structuré à un vecteur plat de mêmes champs et à un modèle tabulaire ou temporel simple. Ajouter CX1-compact complété jusqu’à la même largeur par des copies des mêmes champs ou du bruit train-only. À capacité et budget comparables, si le bras redondant fait aussi bien, la diversité n’est pas l’explication démontrée.
3. **Tester les complémentarités.** Plan minimal à quatre bras : ni A ni B ; A seul ; B seul ; A+B. Pour une configuration d’intérêt, A pourrait être « géométrie locale » et B « position dans la structure et volatilité ». Mesurer le delta apparié sur le même score commun et la stabilité temporelle ; retirer ensuite des familles entières et des échelles. Ne pas choisir des interactions après avoir regardé le holdout.
4. **Regarder ce qui se gagne et ce qui se perd.** Log-loss à horizon physique fixe, Brier de hausse, CRPS, amplitude et queues, débit et mémoire. Comparer à paramètres rapprochés, puis à temps de calcul rapproché si les contraintes divergent. Un succès sur les champs faciles ou une contraction vers zéro ne suffit pas. Respecter les jeux gelés et la règle de non-réutilisation du projet.

## Une preuve de mécanisme, pas une preuve sur BTC

J’ai construit un exemple artificiel où le mouvement dépend de l’accord entre deux signaux A et B, avec 10 % de bruit injecté. Sur 8 192 cas de test distincts des 8 192 cas d’apprentissage, un estimateur par fréquences fait **48,67 %** avec A seul et **50,04 %** avec B seul. Répliquer A **64 fois** donne exactement le même résultat. Les observer ensemble donne **90,26 %** ; le Brier passe d’environ **0,25** pour les témoins à **0,0879**. Ce test montre qu’un signal conjoint peut être invisible dans les tests univariés et que la redondance ne remplace pas la diversité. Par construction, ce n’est ni une mesure de marché ni une validation du modèle de fusion.

**Je ferais donc entrer CX1 dans le premier comparatif.** P1 garde la forme locale ; E1 change l’horloge ; CX1 garde l’horloge et enrichit massivement chaque position. Ce sont trois paris différents. Pour CX1, le bon objectif est **le maximum de contexte distinct et causal** dans un token, pas le maximum de colonnes qui racontent la même chose.
