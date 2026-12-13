# Ce que les rapports 3301–3450 ajoutent au diagnostic

Ces résultats exploratoires réutilisent des dates. Les rapports sont des preuves de mécanisme, de sensibilité ou de performance selon leur protocole, pas 150 réplications indépendantes. Les liens renvoient aux fiches et à leurs rapports gelés.

## 1. Les horloges changent le contenu avant même le modèle

- Au rang 3356, imposer la fraîcheur M1 au vrai point d'origine donne **55,362 %** contre **55,649 %** pour le témoin plus ancien et **55,714 %** CUT. Au rang 3394, **14/40** signes de désaccord de funding changent lorsqu'un relevé indisponible est substitué ; il n'y a qu'au plus huit échéances distinctes. Ni présence d'une donnée dans l'archive ni hausse du nombre de signaux n'établit sa disponibilité avant la décision.
- Dans la [correction de clôture des cinq ports J+1 (3424)](0300.md), deux scores remontent, trois baissent ; aucun ne dépasse TWIN. Le problème est vérifié dans le chemin appelé, pas supposé à partir du nom des variables. Le rang 3423 distingue décalage d'une heure et anticipation de la coupure interne : garder cette distinction pour ne pas invalider à tort un autre essai.
- [Transferts 3433–3436](0301.md) : le résultat Bitfinex doit être calculé à la clôture (730 dates, pas 731). Croiser **place du modèle, place des variables, masque et cible** évite d'imputer à une seule cause la différence. Les labels de deux places diffèrent sur 8 jours près du seuil, à conserver. Le résultat Bitfinex au-dessus de TWIN est descriptif, sans réplication temporelle. À 402/731 fenêtres Binance, ne pas abaisser la garde de >500 pour obtenir un score.

## 2. Un meilleur motif n'est ni une meilleure décision ni un plus grand échantillon

- Aux rangs 3333 et 3344, les variantes adaptative et fixe ferment à peu près autant, mais ne se recouvrent qu'à **environ 31 %** sur les intersections annoncées : elles ne sont pas équivalentes. À 3370, un vocabulaire couvre **4 352/5 440** transitions mais le score directionnel est **50 %**. À 3432, **179** jours ferment avec volume réel et tourné, aucun au même préfixe ; le volume réel perd quand même contre TWIN, même en ne comptant que les jours où il ferme.
- [3445–3447](0302.md) : huit fenêtres sur la même date ne sont qu'un événement daté ; 37 fenêtres de TRAIN donnent sept dates, sous le seuil de 40. Retenir nombre de fenêtres, de dates et de blocs effectivement indépendants séparément. Le rang 3384 illustre le prix de l'erreur : **61,87 %** sur 99 heures et cinq jours mais borne inférieure par jour **53,66 %**.
- Pour chaque proposition, consigner **frontières créées → jours distincts → activations → bascules → poids d'erreurs nouvelles réellement réparées**. Un oracle faible élimine une combinaison de mécanismes et de masque ; un oracle élevé ne prouve aucune aptitude à trier (rangs 3425 et 3431).

## 3. La stabilité au choix du TRAIN manque autant que celle au choix de régime

- [3422 et 3429](0300.md) : un gain du boosting porté par 2018 disparaît sans cette année ; le gain de capacité de la tête à 128 fréquences change de signe quand on modifie TRAIN. Ces axes sont différents. [3449](0302.md) montre pourquoi les retraits d'année favorables ne suffisent pas : volume et mèche restent positifs sous les cinq retraits avec TRAIN principal, tous deux négatifs avec TRAIN court.
- [3441 et 3442](0302.md) : le témoin nominal avec routage garde un signe positif pour deux fenêtres TRAIN disjointes, mais le TRAIN le plus long l'affaiblit et le MONITOR est le même. La borne positive pour cinq comparaisons locales ne corrige pas la sélection entre générations de candidats. À noter comme contrôle utile, pas à promouvoir.
- [3444 et 3450](0302.md) : l'un inverse surtout baisse→hausse, l'autre route via une anomalie de volume et obtient **48,01 %** de réparations pondérées quand il en faudrait **78,6 %** à sa couverture. Un score de risque ou une concordance entre grammaires sans distinguer le sens et sans témoin de même support ne suffit pas.

## Test discriminant proposé, avant un nouvel ajustement

Croiser régime du TRAIN et **taille appariée** pour séparer composition et quantité, avec exactement les mêmes dates d'évaluation. Chaque période d'ajustement doit précéder les labels évalués et les choix du routeur doivent être exclusivement internes à TRAIN. Sur les désaccords, mesurer séparément les signes de bascule et la part des erreurs pondérées **absentes du pool existant**, puis comparer à un témoin d'âge et d'activation. Si les cas nouveaux sont trop rares ou si le gain dépend encore d'un seul bloc, ne pas augmenter la capacité sur ce candidat. Pour la microstructure, dissocier d'abord l'horloge de marché et l'horloge effectivement disponible, sans utiliser comme preuve les timestamps de l'archive. Aucun changement de modèle, d'objectif ou de réserve dans cette synthèse.
