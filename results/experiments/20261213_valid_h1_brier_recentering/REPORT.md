# VALID — Le gain de Brier vient du recentrage, pas du réajustement des rangs

Sur les **25 391** mêmes heures internes, le lecteur de rangs natif donne un Brier de **0,250967** ; le réajuster sur la cohorte CUT améliore à **0,246490**. Mais ajouter à la probabilité native le seul écart de prévalence connu avant chaque pli (CUT moins natif), sans modifier son écart à son seuil, donne **0,246384**. Aucun écrêtage n'a été nécessaire.

- Gain total de Brier : **+0,004476** (positif = perte qui diminue).
- Recentrage de la probabilité sans réajuster : **+0,004582**.
- Reste après réajustement complet : **−0,000106**.
- Sur les 25 113 heures dont la direction n’a pas changé : contribution **+0,004512** au gain global. Les 278 heures qui basculent contribuent **−0,000036**.

Le gain de Brier ne démontre ni meilleur classement des erreurs ni meilleure direction. Même lorsque le seuil dépend légitimement de la cohorte, décomposer le changement de centre avant d’attribuer un gain à la grammaire. Le bras intermédiaire est un diagnostic choisi à l’avance, pas un calibrage validé ni un nouveau score de référence.

[Protocole](PROTOCOL.md) · code et contrôles de conservation à l’addition ; aucun accès à 2017–21 ni à la réserve.