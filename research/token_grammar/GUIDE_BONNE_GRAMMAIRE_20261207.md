# Qu'est-ce qu'une bonne grammaire TRAME ?

Une bonne grammaire ne transforme pas simplement une courbe en texte facile à deviner. Elle découpe le passé en motifs réutilisables **sans effacer ce qui change la probabilité de hausse du BTC à H+1 ou J+1**. La sélection des règles et la preuve d'une amélioration directionnelle sont deux problèmes distincts.

## Tutos annotés

1. [Bob Nystrom, Parsing Expressions](https://github.com/munificent/craftinginterpreters/blob/master/book/parsing-expressions.md) : distinguer alphabet, règles et analyseur. Si deux motifs commencent pareil, spécifier lequel peut se fermer, à quel instant, et comment l'ambiguïté est résolue (priorité écrite ou marginalisation explicite).
2. [Lin et Keogh, tutoriel SAX](https://www.cs.ucr.edu/~eamonn/SAX.htm) : normaliser, segmenter puis quantifier une série. Bonne référence simple à opposer aux découpages événementiels. La moyenne peut effacer une impulsion de fin de bougie : comparer aussi à une fenêtre à résolution fixe qui conserve cette information.
3. [Nevill-Manning et Witten, SEQUITUR](https://arxiv.org/abs/cs/9709102) et [démo GrammarViz](https://grammarviz2.github.io/) : regrouper des motifs récurrents en règles emboîtées. Critère utile pour gérer la taille du dictionnaire, pas pour écarter un événement macro rare. Ne pas réutiliser naïvement une segmentation finale réécrite en voyant toute la séquence : geler les règles par pli, parser sur le seul préfixe et journaliser le moment où chaque fragment se ferme.
4. [Cosma Shalizi, Information for Prediction](https://www.stat.cmu.edu/~cshalizi/dm/19/lectures/17/lecture-17.html) : deux passés peuvent se partager un état s'ils donnent la même loi de la cible. Pour TRAME cela reste une hypothèse à vérifier, car on n'observe qu'une réalisation par origine et les régimes changent. La similarité de forme ou la reconstruction fidèle de tous les points ne suffit pas.
5. [Hyndman et Athanasopoulos, validation chronologique](https://otexts.com/fpp3/toolbox.html#time-series-cross-validation) : rejouer la décision à des origines successives, avec uniquement le passé visible. Tout ce qui apprend (échelles, seuils, dictionnaire et modèle) reste à l'intérieur des plis TRAIN.

## Grille à utiliser avant d'ajouter un score

| Priorité | Test concret dans TRAME | Ce qui ferait rejeter la proposition |
|---|---|---|
| 1. Causalité | Modifier tout le futur et rejouer le journal des tokens émis ; geler le vocabulaire par pli ; jointures as-of des chiffres d'époque ; ne pas donner au fragment ouvert sa durée future. | Un token passé change, ou sa date dépend d'un paquet non disponible. |
| 2. Découpage et syntaxe | Écrire la règle de fermeture, de chevauchement/priorité et le repli. Essayer deux chemins de même histogramme mais d'ordre différent ; une vraie syntaxe doit les distinguer lorsque l'hypothèse le prévoit. | Frontière généralement imposée par le minimum de durée, structure qui se réduit algébriquement aux marges, règle instable ou repli mal défini. |
| 3. Couverture et robustesse | Compter règles actives, fragments ouverts, fréquence du repli et symboles rares, par année et régime. Vérifier le contraste face à permutation de durée comparable ; évaluer séparément sensibilité aux trous, au changement de place et à la dernière minute. | Gain entièrement porté par un petit lot, le calendrier, le prix exact de départ, une seule valeur manquante ou une durée mal appariée. |
| 4. Parcimonie mesurée | Comparer un alphabet petit et riche, faire des ablations. Mesurer complexité du dictionnaire + encodage, rapportée à la minute ou au jour (pas seulement bits/token si les durées diffèrent). | Ajouter du contexte multiplie les symboles non vus sans gain : factoriser au lieu de créer un identifiant par combinaison. |
| 5. Utilité cible | Mêmes origines et mêmes étiquettes BTC, mêmes données et même budget ; CUT/TWIN et version tabulaire en contrôle. Rapporter exactitude équilibrée, Brier, différence de log-loss en bits/origine (gain prédictif, pas information mutuelle), décisions réparées et dégradées, incertitude par blocs. | Seul le prochain token devient prévisible. Un résultat exploratoire ne confirme pas 60 % ou 70 % : la confirmation demande une fenêtre indépendante préspécifiée. |

Ces critères ne se compensent pas : une fuite invalide le score ; une faible taille du dictionnaire ne remplace jamais une amélioration à la cible. Deux des pièges sont déjà visibles dans TRAME : [SYLLABLE](../../results/experiments/20261206_s3r_exotic_syllable/REPORT.md) rendait le prochain symbole plus prévisible sans gain directionnel net ; [WICKVETO](../../results/experiments/20261207_s3r_d1_wickveto/REPORT.md) se refermait à la première coupe autorisée dans 74,2 % des cas.

## Hypothèse à préenregistrer : un token riche, mais composé

Représenter un token comme **primitive stable + champs de contexte factorisés + règle d'assemblage**. Exemple : une primitive `rejet_haut` peut transporter le rang de volume, un contexte de régime et une intensité multi-échelle séparément. La règle `impulsion → rejet → retour` apprend une composition sans avoir besoin d'avoir vu l'identifiant exact de chaque combinaison. Un capteur macro qualifié peut entrer comme champ avec âge et indicateur de présence, sans redécouper arbitrairement l'historique.

Piloter à H+1 et J+1 séparément. Croiser **découpage fixe / fragments événementiels** avec **ordre des motifs réel / contrôle sans syntaxe**. Le contrôle conserve les mêmes motifs et durées appariées, mais détruit leur ordre ou leur alignement. Fixer un décodeur, les données, le seuil, les budgets et les quatre bras avant calcul. Définir à l'avance le comportement des fragments ouverts (préfixe observé seulement) et de l'inconnu (primitive rare ramenée au parent, contexte conservé). Ajouter une fixture où les marges sont identiques mais la cible synthétique dépend de l'ordre. Si la fixture passe mais que le gain ne tient pas sur le BTC, documenter l'échec plutôt que de réajuster l'alphabet sur le même lot.

Ce guide transfère des principes de parsing et de prévision, pas une preuve que SAX ou SEQUITUR améliore Bitcoin. Aucun nouveau backtest n'est présenté ici.
