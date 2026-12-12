# Deux horloges imprécises : fermer seulement si l’ordre ne change pas la lettre

[Protocole](PROTOCOL.md) · [Code et témoins](check.py). **10 000 lots synthétiques** à quatre événements, dont 6 400 compatibles avec l’horloge et l’ordre par source. L’analyse par états atteint exactement le même ensemble de lettres que la recherche naïve par permutation et affectation d’horodatages. Inverser le tableau d’entrée à identifiants constants ne modifie aucun résultat. Un lot sans confirmation de complétude reste ouvert.

| État | Cas compatibles |
|---|---:|
| Même première lettre non vide pour tous les ordres | 2 270 (35,47 %) |
| Aucun motif dans aucun ordre | 1 248 (19,50 %) |
| Résultat ambigu (absence ou lettre différente) | 2 882 (45,03 %) |
| Dont lettres de signes opposés possibles | 336 (5,25 % de tous les compatibles) |

Le parseur qui impose un seul ordre ferme 5 008 fois ; **2 738 de ces clôtures (54,67 %) ne sont pas invariantes**. Contre-exemple à intervalles tous égaux : A₁ −, A₂ + et B₁ +, B₂ −. L’ordre A₁,A₂,B₁,B₂ confirme + en premier ; B₁,B₂,A₁,A₂ confirme −. Même contenu et même durée, frontières distinctes. Les 3 600 lots impossibles ne valent pas « absence de motif ».

Ce mécanisme peut traiter les conflits entre sources dont l’heure est attestée par un intervalle, pas résoudre une absence de preuve sur le délai de réception. Ne pas appliquer au marché avant de vérifier ce délai, l’ordre interne et la complétude des lots. Comparer ensuite à un témoin qui ferme aussi rarement sans regarder l’accord. Aucun prix, aucun score, aucune réserve ouverte.
