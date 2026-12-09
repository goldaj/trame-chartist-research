# H1-920 · WORLDCAPACITY
Sur le **même token** BTC/ETH + M2/CPI que H1-916, peut-on faire mieux avec un réseau non bayésien plus large, entraîné plus longtemps ? [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/worldcapacity_h1_920.py) · [Agrégats](metrics.json).

Sur les mêmes **6 164 heures** :
- CUT **53,651 %**, Ridge avec interactions **53,439 %** (rejoué exactement).
- Réseau 8 unités : **53,111 %** après 20 passes, **53,716 %** après 160 (56 décisions changées pour le second).
- Réseau 48 unités : **53,375 %** après 20 passes, **53,651 %** après 160. Le bras principal change **zéro** décision in fine, pareil avec les horloges seules ou les chiffres d’une édition précédente. La correction moyenne en valeur absolue du bras principal n’est plus que 0,00000189 en probabilité.

Sous ce réglage, la baisse du coût d’entraînement s’accompagne de l’effacement presque complet de la correction. La pénalité sur deux couches n’est pas équivalente à celle de Ridge sur la fonction : le résultat ne permet pas de dire que la taille des modèles est inutile. Il donne plutôt un témoin de régularisation (et non un signal prédictif à sélectionner). L’effet nominal de +0,065 point avec 8 unités ne constitue pas un gain établi. Prochaine vérification utile sur ce volet : iso-régularisation à amplitude de correction comparable sur TRAIN, puis essai gelé hors TRAIN.

4 200 heures TRAIN, sept mois M2 et huit éditions CPI ; pas d’accès à la réserve ni de GPU. Trois graines couplées ; deux replays privés et agrégés identiques. Tests synthétiques sur optimisation et indépendance des labels d’évaluation. Aucun cours ou fichier individuel publié. Même grammaire WORLDSTATE, donc aucun ajout au registre des grammaires.
