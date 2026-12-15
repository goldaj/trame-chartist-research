# GRAM · Trois contextes dans un jeton : seuls 38 des 168 assemblages existent

Un jeton réunit un mouvement très court (deux pas), un plus long (six pas) et un état de découpe au changement de signe. Ces trois champs ont séparément 3, 7 et 8 valeurs possibles. Le produit prévoit 168 jetons, mais **seulement 38** sont réalisables quand les trois lectures se terminent ensemble. Déplacer la lecture courte au début de la même fenêtre à six pas rend **50** jetons réalisables, sans changer l'alphabet ni la distribution marginale d'aucun champ. L’alignement change donc la syntaxe du jeton et pas seulement sa quantité d’information apparente.

| Encodage sur 16 384 mots synthétiques équiprobables | États possibles | Entropie idéale du jeton |
|---|---:|---:|
| Trois champs pris sur des chemins indépendants | 168 | 6,474 bits |
| Lecture courte au début du bloc long | 50 | 5,364 bits |
| Lectures à la même origine | 38 | 4,707 bits |

Exemple de contrainte : si les deux derniers pas somment à −2, les quatre précédents ajoutent au plus +4; le bloc complet ne peut donc pas valoir +4. Et même parmi les couples court/long réalisables, 82 associations avec l'état de découpe sont absentes à l'origine commune. Un code fixe qui numérote seulement les états réalisables demande 6 bits plutôt que 8 pour numéroter les 168 combinaisons. Une factorisation idéale dépense en moyenne 1,500 bit pour le court, 2,031 pour le long sachant le court et 1,176 pour l’état sachant les deux. Aucun gain comptable ne tient ici compte du coût du dictionnaire, de la maintenance ou d’un changement de distribution.

Conserver les champs distincts avec des contraintes de compatibilité permet de représenter beaucoup de contexte sans allouer un identifiant à chaque combinaison. Cela ne dit pas quels champs prédisent un marché. Vérification des émissions préfixe par préfixe. [Protocole](PROTOCOL.md) fixé au commit `b4ee02dc9cd9117ef299195ed54df7e318ad44c5`; `python check.py`, [comptes](metrics.json). Réserve fermée.