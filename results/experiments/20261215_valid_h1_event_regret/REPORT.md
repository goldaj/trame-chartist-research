# VALID — mémoire des 8 derniers désaccords du sélecteur H+1

Conserver seulement les 8 derniers désaccords clos, au lieu de tous les verdicts depuis un nombre de jours fixe, permet de réagir beaucoup plus souvent. Le routeur bascule sur 179/2 028 désaccords en 2020 (8,83 %) et 243/1 828 en 2021 (13,29 %). Le plus ancien verdict sélectionné date de 38 h puis 42 h en médiane. Le témoin à 7 jours ne bascule que 8 fois en 2020 et jamais en 2021. Retarder de 24 h les derniers verdicts ne supprime pas les bascules (183 et 275).

**Pas de gain transférable.** Sur 8 760 puis 8 759 origines, le routeur fait **56,59 % contre 56,82 %** en 2020 (80 erreurs corrigées, 99 créées), puis **53,89 % contre 53,81 %** en 2021 (125 corrigées, 118 créées). Gains et IC95 % par semaine : −0,23 point [−0,53 ; +0,08] et +0,08 [−0,28 ; +0,49]. Brier légèrement dégradé puis amélioré. Le témoin retardé reste autour de CUT aux deux dates. Le changement de cadence rend le routeur plus actif mais n’apporte pas de preuve qu’il choisit mieux quand basculer.

Aucun fit. Embargo d’une heure entre verdict et décision, mutation des verdicts futurs sans effet. Prévisions gelées et empreintes dans le code, aucune réserve. Rejeu `python check.py <racine archives de prévisions>`. [Protocole](PROTOCOL.md), [chiffres](metrics.json).
