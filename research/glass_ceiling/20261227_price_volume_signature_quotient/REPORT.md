# Quotient de la signature antisymétrique prix-volume

[Protocole](PROTOCOL.md) gelé au commit 7a44da31667f51a1cfadf938b1f56ab2c25c469d. 87 380 extensions et 145 636 insertions contrôlées exactement, fixtures PASS.

**Identité :** l'ajout de (u,v) à l'état (U,V,A) donne (U+u,V+v,A+U v−V u), par séparation des paires impliquant la nouvelle lettre. En ajoutant x puis −x, les deux variations du cumul s'annulent et la somme des deux variations d'aire est 0, puisque cross(x,−x)=0. L'insertion n'affecte donc pas la signature du suffixe suivant ; elle peut affecter le temps, la longueur et le dernier signe, à conserver s'ils servent au décodeur.

| Longueur | Mots | Signature exacte | Signe d'aire + fins | Exacte + dernier u |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 |
| 1 | 4 | 4 | 4 | 4 |
| 2 | 16 | 13 | 13 | 14 |
| 3 | 64 | 40 | 40 | 44 |
| 4 | 256 | 95 | 55 | 120 |
| 5 | 1024 | 204 | 100 | 272 |
| 6 | 4096 | 389 | 115 | 554 |
| 7 | 16384 | 680 | 184 | 1016 |
| 8 | 65536 | 1113 | 195 | 1720 |

À n=8, 65 536 mots deviennent 1113 signatures exactes, 195 avec signe d'aire seul et endpoints. Ajouter le dernier signe reste relativement compact : 1720. Exemple synthétique de perte : [(-1,-1),(1,1)] et [(1,-1),(-1,1)] ont la signature (0,0,0) mais dernier u opposé. Ce quotient est suffisant pour poursuivre le calcul de l'aire, **pas** pour préserver toutes les informations potentiellement prédictives d'un chemin. Le signe seul n'est pas nécessairement suffisant pour l'extension ; garder A exact dans l'état même si le token émis est discret. [Code et agrégats](metrics.json), exécution `node run.js`, aucun fit marché ; le lot J1 d'aire n'a pas montré de gain directionnel.
