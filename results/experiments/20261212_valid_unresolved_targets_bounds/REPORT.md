# Combien de cibles manquantes peuvent invalider un score ?

[Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](METRICS.json). Avec les décisions déjà gelées, la borne basse exacte attribue à chaque cible inconnue le contraire de la décision, la borne haute lui attribue la décision. Changer une cible manquante de « correcte » à « fausse » retire un succès et une observation à une classe, puis ajoute un échec à l’autre : aucun des deux rappels ne monte. Le résultat suppose les deux classes présentes parmi les cibles observées. Les **4 900 configurations** numériques concordent avec l’énumération.

| Illustration, 180 cibles observées et 63,33 % sur celles-ci | Borne basse | Borne haute |
|---|---:|---:|
| Aucune inconnue | 63,33 % | 63,33 % |
| 7 inconnues | 60,96 % | 64,70 % |
| 10 inconnues | 60,00 % | 65,26 % |
| 18 inconnues | 57,58 % | 66,67 % |

Il faut compter séparément **une source d’entrée manquante** (le repli TWIN/CUT donne encore une décision) et **une vérité terrain manquante** (aucun mode de score ne doit juste écarter ces jours). Ces bornes traitent les cibles inconnues, pas l’incertitude d’échantillonnage ; une borne à 60 % dans le tableau n’est pas une confirmation à 95 %. Avant fenêtre indépendante, figer le calendrier, le journal des décisions et la procédure de récupération de la vérité terrain. Aucune collecte, aucun cours, ajustement ou réserve. `node check.mjs`.
