# VALID — Plafond du seul compromis strict

Deux relectures identiques. Même si un routeur corrigeait **toutes** les erreurs de CUT/TWIN sur les 1 255 compromis horaires / 78 quotidiens et n’en créait aucune, il plafonnerait à **57,052 % H+1 et 55,944 % J+1**. Le résultat suppose les références inchangées hors de ces masques. Ce sont des bornes théoriques calculées après coup, jamais des scores de modèle. La frontière de conflit complète n’a pas ce problème de couverture (plafond idéal 75,519 % / 76,717 %), mais son modèle testé n’apporte pas de gain robuste.

En réalité, ajouter le champ ne change que quatre décisions sur les compromis à chaque horizon, plus 17 hors compromis à H+1 en raison de l’ajustement global. Ne pas confondre les deux usages ; ne pas chercher à atteindre 60 % uniquement en corrigeant ce sous-ensemble. Aucun fit, réserve fermée.
