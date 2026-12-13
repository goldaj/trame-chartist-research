# VALID · Le dictionnaire de veille est stable à minuit, pas si l’on antidate ses mots

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Rejeu sur les **1 826 jours** Bitstamp de la [grammaire publiée](../20261213_d1_previous_word_dictionary/REPORT.md), même alphabet et même dictionnaire de veille, jusqu'à six lettres. Les **10 813 tokens finaux** et le taux de compression correspondent exactement. Calendrier UTC, empreintes et invariance du journal à chaque préfixe vérifiés.

| Événement | Effectif |
|---|---:|
| Tokens confirmés avant minuit | 8 702 |
| Tokens confirmés par la dernière clôture horaire, sans intervention de fin de session | 430 |
| Tokens qui restent ouverts jusqu’à la fin explicite de session | 1 681 |
| Tokens émis une heure après la dernière heure qu'ils consomment | 6 502 |
| Préfixes incomplets affichant une frontière fictive si on les clôture trop tôt | 33 011 / 41 998 |

La dernière ligne touche **tous les jours** de cette cohorte, mais ne concerne **pas** le J+1 publié après vrai minuit. Retarder de l’heure de fin du contenu à l’heure de prise de connaissance évite la rétraction. Dans un futur transfert à H+1, comparer les tokens *émis* et le tampon encore ouvert, jamais le découpage final recopié dans les heures passées. Aucun score prédictif ni fit ; dates seules relues dans la référence, réserve fermée, rien d’individuel publié.
