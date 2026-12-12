# Horloge de contre-mouvement — résultat structurel

[Protocole avant exécution](PROTOCOL.md) · [Code](check.py). Rejeu : `python check.py`, Python standard, un seul processus, 1 024 chemins exhaustifs, aucune donnée de marché.

- Le raffinement en unités monotones et la symétrie du signe conservent les frontières et les compteurs résiduels (avec symétrie des contenus) sur 1 024/1 024 chemins pour les deux parseurs. En effet, le parseur consomme le même mot de signes après raffinement ; intervertir U et D ne modifie ni min(U,D), ni U+D.
- La règle ferme 0/1/2 tokens sur **224 / 712 / 88** chemins. Ses frontières coïncident avec l'horloge de variation sur **212/1 024** ; **616/1 024** changent en renversant l'ordre des incréments (à variation totale et déplacement constants).
- Parmi 46 groupes à déplacement, variation et compte du témoin fixes, **24 groupes (800 chemins)** regroupent plusieurs jeux de frontières proposés. Exemple : déplacer l'unique saut +2 de la cinquième à la quatrième position sur `−2,−2,−2,−2,+2` laisse les deux frontières du témoin à 4 et 8 ; la frontière du contre-mouvement passe de 10 à 8.
- Le seuil peut laisser un mouvement monotone sans token fermé. C'est une perte de couverture réelle ; ne pas la masquer en comparant uniquement les tokens terminés. L'invariance au découpage monotone ne garantit rien si un sous-intervalle peut contenir un retournement inconnu. Pour un éventuel essai : flux causal, couverture mesurée à chaque origine, état incomplet conservé, bornes de durée et contrôle à couverture/budget appariés.

Aucun score de direction, aucun accès à la réserve et aucun ajout au compteur canonique.