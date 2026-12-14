# D1 · Le croisement yen/franc × volatilité obligataire ne bat pas TWIN

Protocole préalable 262db098cf4c0b653f73218bacfcd658f5890fcd. 589 jours TRAIN, 448 appariés sur 730 MONITOR 2020–21 et 282 replis exacts. Vérifications UTC, fréquences et calendriers : aucun saut de séance traité comme variation quotidienne. Au retard, on utilise la dernière séance **commune** disponible de plus ancienne, avec même masque de fraîcheur. 214/448 états ont des signes de croisement et résidu obligataire opposés aux deux horloges, pas nécessairement les mêmes jours ; ceci n'est pas une attribution de risque. Trois fixtures minuit passent ; aucun accès réserve.

| BA avec repli | Premier minuit | Retard d'une séance commune |
|---|---:|---:|
| TWIN gelé | 56,403 % | 56,403 % |
| Socle âge / VIX / USD-CAD | 53,669 % | 54,272 % |
| + FX et volatilité, additif | 52,012 % | 55,151 % |
| + interaction | 52,414 % | 54,698 % |

L’interaction fait 55 réparations/79 dégradations puis 26/35 avec retard. Delta par blocs du bras croisé face à l’additif [−0,183 ; +0,992] pp puis [−1,813 ; +0,907] pp. Aucun avantage stable du produit, ni gain confirmé contre TWIN. Les archives actuelles et la convention de décalage ne prouvent pas le premier millésime reçu. Aucun résultat unitaire ni choix favorable de calendrier après score.
