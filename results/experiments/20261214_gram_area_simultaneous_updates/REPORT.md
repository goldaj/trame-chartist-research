# GRAM — ne pas inventer l'ordre à l’intérieur d’un créneau

Pour deux mouvements simultanés (dx,dy), le terme d’aire de base est x·dy−y·dx. Passer par x puis y ajoute dx·dy ; passer d’abord par y le soustrait. En l’absence d’ordre constaté, le premier franchissement n’est admissible que s’il a même créneau et même signe sous les deux séquences possibles, pour toute l’histoire. Le calcul conservateur par intervalle reproduit exactement le certificat du programme exhaustif pour les **46 656 mots synthétiques**.

| Résultat | Mots |
|---|---:|
| Même émission certaine, créneau et signe | 1 088 (2,33 %) |
| Aucun ordre ne produit d’émission | 538 |
| Émission ambiguë (date, signe ou absence) | 45 030 |
| Lecture « x puis y » émet sans certificat | 31 998 |
| Lecture atomique émet sans certificat | 25 852 |

Le résultat atomique (y compris absence de token) est **impossible sous les deux ordres séquentiels admissibles** dans 352 cas. Ce n’est pas une erreur pour un modèle réellement atomique : c’est une erreur si ce résultat est interprété comme un fait d’ordre intraintervalle. Les 64 témoins sans mises à jour simultanées concordent. Exemple : après quatre pas (1,0), un pas joint (1,1) peut déclencher au cinquième créneau ou ne jamais déclencher dans le mot. Le test traite la frontière à la fin du créneau, non au milieu de l’actualisation.

**Limite.** L’alphabet synthétique surreprésente volontairement les mises à jour à deux jambes ; les fréquences ne sont pas des taux de marché. Avant un pilote sur deux instruments, utiliser soit des mises à jour appariées dont l’ordre de réception est attesté, soit un modèle atomique explicitement défini avec un témoin certifié. La politique de certificat ne doit pas compter un token ambigu comme émission, ni comme point de marché manquant.

Rejeu : `python area_simultaneous_updates.py`. Aucun prix, aucun label et aucun score BTC.
