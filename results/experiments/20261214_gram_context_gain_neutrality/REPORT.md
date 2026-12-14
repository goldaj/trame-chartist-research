# Un codeur qui ne retient rien coupe davantage que le codeur d’ordre deux

Sur **4 096** mots de 12 signes, quatre variantes et 212 992 vérifications de préfixe. Les comptes utiles évoluent tous en ligne ; le contrôle uniforme, lui, ne retient jamais l’historique pour sa prévision du signe.

| Bras | Clôtures de segment | Gain avant le cap | Cap seul | Seuil au cap | Mots différents de la coupe fixe |
|---|---:|---:|---:|---:|---:|
| Ordre deux, crédit brut | 12 608 | 10 688 | 1 728 | 192 | 3 856 |
| Probabilité 1/2 permanente | 13 576 | 12 552 | 832 | 192 | 3 968 |
| Ordre deux, contexte déjà vu exigé | 5 080 | 1 552 | 3 312 | 216 | 1 352 |
| Ordre un, contexte déjà vu exigé | 5 212 | 2 116 | 2 952 | 144 | 1 688 |

Les frontières de l’ordre deux brut sont **identiques** à l’uniforme sur 2 800 mots (68,36 %). Exiger du contexte vu change réellement le découpage et ramène les clôtures précoces de 10 688 à 1 552. À ce seuil et ce cap, l’ordre un crédite plus souvent un contexte déjà rencontré que l’ordre deux. Ce résultat sépare le biais de réinitialisation de la structure exploitable ; il ne montre pas que l'ordre deux sera moins performant sur des séquences plus longues.

Rejeu `node fixture.cjs`. Pour porter une variante au marché, garder le témoin uniforme et la coupe fixe, ne pas créditer le contexte quand il est nouveau, comparer à nombres d’activations et fenêtres informatives égaux. Pas de score directionnel.
