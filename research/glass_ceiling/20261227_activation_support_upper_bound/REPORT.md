# Plafond indépendant du modèle pour une activation rare

[Protocole](PROTOCOL.md) gelé au commit abc994a2dd3e50bd364e00bc90afed5a5eab1d21. 115 600 couples de masques erreur/activation, 2 414 916 actions de correction exhaustives, assertions PASS en entiers.

**Preuve.** Pour chaque classe k, le nombre maximal de points que le candidat peut corriger sans introduire d'erreur est |A∩E∩classe k| ; il ne peut modifier les décisions hors A. Le gain maximum de BA est donc la demi-somme des deux nombres divisés par leurs effectifs de classe, et est au plus (1/2)Σ min(a_k,e_k)/n_k. Si on connaît uniquement la taille totale de A, la borne la plus optimiste alloue les corrections aux erreurs de classe la moins nombreuse jusqu'à épuisement, puis l'autre. Cette borne est atteignable pour un oracle libre sur les erreurs, pas pour un modèle causal donné.

| Lot historique | BA base | Minimum d'activations parfaitement réparatrices pour 60 % | Plafond si 5 activations | si 20 | si 50 |
|---|---:|---:|---:|---:|---:|
| 2019AugSep | 54.903 % | 72 | 55.258 % | 56.323 % | 58.454 % |
| 2019NovDec | 57.119 % | 42 | 57.466 % | 58.508 % | 60.591 % |
| J1 COUNT 2020/21 | 59.011 % | 7 | 59.761 % | 62.014 % | 66.518 % |

Exemple COUNT J1 : n0=333,n1=398, corrects224/202 déduits des agrégats LAST et des réparations/harm déjà publiés. Au moins **7** corrections parfaites dans la classe minoritaire sont nécessaires pour 60 % ; 5 activations ne suffisent jamais, même avec connaissance de la réponse. H1 août–sept 72 nécessaires, nov–déc42. Cela donne un filtre de faisabilité avant de dépenser du calcul, à appliquer en TRAIN : si la couverture des erreurs à corriger ne permet pas la cible, ne pas retuner pour forcer le masque. Il ne garantit ni la qualité du routeur, ni le transport du masque, ni une borne confirmatoire. Ne s'applique pas si la décision change hors activation. [Code et agrégats](metrics.json), données uniquement agrégées existantes, aucun fit marché/réserve.
