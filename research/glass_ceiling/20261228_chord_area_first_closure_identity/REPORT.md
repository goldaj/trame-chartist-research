# Identité de première clôture de l'horloge aire/corde

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/303d4316e61e4cfc7348362e4753b1345eb3487a/research/glass_ceiling/20261228_chord_area_first_closure_identity/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json)

## Proposition

Écrire N_n=∑r_i, C_n=2∑P_i−(n+1)N_n=∑(n+1−2i)r_i. Alors C_n=C_{n−1}+N_{n−1}−(n−1)r_n. Si la première clôture strictement déclenchée par N_n C_n<0 arrive à n≥4, le dernier déplacement r_n a strictement le même signe que N_n.

Preuve : si N_n>0 et r_n≤0, N_{n−1}>0. Le préfixe n−1 est admissible et n'a pas déclenché, donc C_{n−1}≥0. La récurrence donne C_n>0, contradiction. Le cas N_n<0 est obtenu par réflexion. Le cas N_n=0 ne déclenche pas. À longueur 8, l'implication ne concerne que l'événement strict, pas l'expiration. À n=3, le préfixe2 n'était pas admissible : [−1,+2,0] donne N=+1,C=−2, dernier 0 ; [−2,+4,−1] donne N=+1,C=−2, dernier négatif. Les exemples sont synthétiques.

## Contrôles exacts

625 536 mots non vides vérifiés (488 280 à cinq niveaux jusqu'à8, 137 256 à sept niveaux jusqu'à6). Récurrence et forme linéaire exactes ; aucune exception à partir de n4 sur tous les premiers déclenchements. Deux contre-exemples longueur3 sur le premier alphabet et huit sur le second. 19 symboles (durée, signe N, signe C, déclenchement) réalisés à cinq niveaux : deux paires opposées pour chaque longueur3–7, neuf couples possibles au cap8. Pour une clôture strictement déclenchée après trois, les deux signes du contenu sont donc déterminés par le dernier déplacement. Contrairement à un test de comportement sur toutes les origines, cela ne concerne **que l'instant d'émission**.

## Diagnostic descriptif BTC D1 avant 2022

CSV épinglé, aucune cible future ni calcul de prévision. 803 fermetures (682 strictes, 121 expirations). Les 291 déclenchements de longueur4–8 satisfont tous le théorème ; 24/391 déclenchements à longueur3 ne le satisfont pas, comme prévu par la garde min3. 

| Âge du dernier token (jours) | Origines 2020–21 | Signe net du token distinct du dernier déplacement courant |
|---:|---:|---:|
| 0 | 157 | 13 |
| 1 | 158 | 97 |
| 2 | 158 | 66 |
| 3 | 76 | 44 |
| 4 | 60 | 34 |
| 5 | 48 | 19 |
| 6 | 39 | 18 |
| 7 | 35 | 21 |

L'âge 0 combine déclenchements et expirations : 13/157 différences ; après l'émission 299/574 différences (52,09 %). Le dernier signe à l'origine de décision ne doit donc pas être confondu avec le signe au moment de la clôture du token. En somme, une grande partie de la nouveauté du contenu peut être un retard temporel : la qualité doit rester comparée à des témoins de contenu et durée, pas à l'occupation du vocabulaire. Aucune affirmation causale au sujet du marché ni nouveau fit. La faiblesse du pilote J1 reste inchangée.

Rejouer `node run.js <CSV limité aux 3654 lignes>`. Pas de prix, signal individuel ni réserve.
