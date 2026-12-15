# H1 — La bonne attribution des retours évite un artefact, mais ne bat pas CUT

Deux lots de **8 760 cibles** chacun. Six cellules déterminées sur 2019 par le côté du seuil et les tertiles de marge. Aucune autre variable, seuil natif maintenu.

| Variante | Score directionnel 2020 | Score directionnel 2021 | Brier 2020 / 2021 |
|---|---:|---:|---:|
| CUT | 56,830 % | 53,807 % | 0,24424 / 0,24822 |
| Correction globale en ligne | 56,753 % | 53,744 % | 0,24426 / 0,24826 |
| Six cellules figées | 56,830 % | 53,807 % | 0,24514 / 0,25035 |
| Six cellules, retour à sa cellule d’origine | 56,551 % | 53,699 % | 0,24444 / 0,24803 |
| Témoin négatif : retour à la cellule de réception | 43,170 % | 46,193 % | 0,32053 / 0,31331 |

Le témoin à la réception attribue **6 996 / 6 880** réponses à une autre cellule sur 8 759 par lot. Après correction il inverse **exactement toutes** les décisions de CUT dans les deux lots ; **il est dégénéré et exclu de tout menu oracle**, non une source de diversité. L’attribution correcte répare 236/655 erreurs mais en ajoute 264/668. L’amélioration Brier de 2021 vs CUT reste incertaine (+0,00019, IC apparié d’environ −0,00042 à +0,00083). Aucun gain directionnel.

Le test de mutation causale passe. Une réponse entre à sa clôture, avec exclusion commune des trous sans catégorie de réception vérifiée. Le flux d’apprentissage compte les mêmes retours dans les deux bras comparés ; seul leur rattachement change. Conserver le contexte d’origine dans la boucle en ligne, sans confondre l’échec du témoin et un bénéfice du candidat contre CUT. Réserve fermée. Rejeu sous verrou H1, un fil : `python check.py` depuis la racine du pack. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
