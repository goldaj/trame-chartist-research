# J+1 · L’heure de fermeture ne bat pas le témoin horaire simple

Sur **les mêmes 365 jours de 2021**, TWIN fait **55,698 %**. La tête qui reçoit l’heure des deux fermetures obtient **56,486 %** (+0,789 point ; IC mensuel descriptif **[−0,790 ; +2,358]**), avec **7 réparations et 4 dégradations**. Le modèle qui reçoit seulement l'heure de la première impulsion de chaque place fait **56,635 %** (+0,937 point ; intervalle aussi compatible avec zéro). Le côté de la fermeture seul tombe à **52,956 %** (10 réparations, 20 nouvelles erreurs).

Tous les bras apprennent sur les **56 mêmes fenêtres 2020** et ne peuvent changer TWIN que sur les **61 mêmes fenêtres 2021**. Le correcteur à horaires de fermeture ne dépasse donc ni un témoin de même dimension ni, de façon établie, le repère. Il est descriptivement à **−0,149 point** de l'heure des premières impulsions, avec 14 réparations et 14 dégâts contre ce témoin. Ce dernier n'est pas promu : son intervalle couvre zéro et 2021 n'est pas une validation indépendante. Le seuil de 60 % n’est pas franchi.

Les 716 fenêtres communes, les 56/61 activations, les empreintes des archives et les trois fixtures UTC ont été reproduites. La disponibilité est simulée à la clôture d'archive, sans horodatage de réception ; réserve fermée, aucun prix ou résultat individuel. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
