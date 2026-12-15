# GRAM — Une boucle peut fermer un token même si le chemin l’efface ensuite

Même durée, mêmes huit pas, mêmes extrémités. Dans la fixture, un chemin tourne dans un sens puis dans l’autre : son aire orientée finale est nulle. Un trajet fait d’allers-retours droits a lui aussi une aire finale nulle. Le premier déclenche pourtant une frontière au troisième pas, le second n’en déclenche aucune.

Sur **2 520 permutations**, **992** ont une aire finale nulle. Parmi elles, **344 (34,68 %)** franchissent d’abord le seuil orienté : 172 dans chaque sens. Une fenêtre fixe qui ne conserve que l’aire finale et l’histogramme les confond. Un témoin qui conserve **le premier franchissement** sans changer ses frontières peut les distinguer : c’est donc le bon comparateur pour isoler l’effet du découpage de l’effet du contenu.

**22 680 préfixes** et **22 680 attentes vides** passent : aucune frontière passée n’est reconstruite à partir du mouvement futur, une attente sans nouvel événement n’ajoute pas de signe, et permuter les deux canaux inverse l’orientation sans déplacer la frontière. Les pas synthétiques sont parfaitement synchronisés et dans la même unité ; en marché, il faudra qualifier l’ordre des arrivées et normaliser sur TRAIN, sans transformer un canal manquant en zéro. Cibles H+1/J+1 inchangées. Aucun score de marché.

Rejeu `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
