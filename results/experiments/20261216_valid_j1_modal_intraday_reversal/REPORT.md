# VALID · L’ordre du mouvement de la veille ne permet pas de choisir le mode plutôt que TWIN

Arbitre ajusté sur **99 désaccords en 2020**, évalué sur **71 désaccords parmi 365 jours en 2021**. Le décodage suit le dernier résultat uniquement quand il était clos au moment d’émettre le suivant. L’ordre indique laquelle des deux demi-journées précédentes allait dans le sens prévu par TWIN.

| Arbitre | Brier des réparations ↓ | AUC des réparations, comparaisons dans le même mois et même signe TWIN | Bascules |
|---|---:|---:|---:|
| Fréquence globale, figée | 0,25775 | 50,00 % | 0 |
| Fréquence globale, réapprise | **0,25629** | 19,48 % | 0 |
| Signe de la veille, réappris | 0,26130 | 25,97 % | 0 |
| Ordre réel, figé | 0,25699 | 50,65 % | 0 |
| Ordre réel, réappris | 0,26055 | 36,36 % | 0 |
| Ordre échangé à l’inférence, réappris sur ordre réel | 0,25923 | 38,31 % | 0 |

La BA reste à **55,70 %**, exactement TWIN, pour tous les bras. Les 71 cas se répartissent en 15, 14, 27 et 15 selon l’état intrajournalier ; le compteur réel réappris ne reconnaît pas mieux les corrections que le même compteur interrogé dans l’ordre inverse. Le bras figé classe à peine mieux que l’égalité après appariement et ne dépasse jamais 0,5. Pas de raison de chercher après coup un autre seuil sur ce même lot. Cette grille ne teste ni d’autres segmentations ni l’indépendance d’un nouveau lot.

Précontrôle UTC et mutation des réponses après coupure vérifiés. Aucun accès à la réserve. [Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), `PYTHONPATH=. python check.py frozen_loader.py` depuis la racine des entrées qualifiées.
