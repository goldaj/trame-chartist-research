# Produit exact de deux grammaires enchevêtrées

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/05d0e98128f6964c43a7fee586763a161c68fcf6/research/glass_ceiling/20261227_interleaved_parser_product/PROTOCOL.md). Automates DYN/SWAP et FIX2/FIX4, BFS complet des états atteignables sous deux alphabets d'entrée, raffinement stable, congruence vérifiée. Aucune donnée marché.

| Paire | Entrée | États accessibles | Stables accessibles / produit individuel stable | États minimaux Mealy | Couples de fermetures possibles |
|---|---|---:|---:|---:|---:|
| DYN+DYN | common | 49 | 42 / 1764 | 12 | 2 |
| DYN+DYN | independent | 1809 | 1764 / 1764 | 144 | 4 |
| DYN+SWAP | common | 331 | 324 / 1764 | 54 | 4 |
| DYN+SWAP | independent | 1809 | 1764 / 1764 | 144 | 4 |
| DYN+FIX2 | common | 97 | 90 / 252 | 30 | 4 |
| DYN+FIX2 | independent | 269 | 252 / 252 | 48 | 4 |
| DYN+FIX4 | common | 231 | 216 / 588 | 72 | 4 |
| DYN+FIX4 | independent | 617 | 588 / 588 | 96 | 4 |

## Résultat structurel

- DYN+DYN, même courbe : 42 états stables sur 1 764 produits possibles, 12 états minimaux, seulement fermeture simultanée ou aucune. C'est la copie du même parseur, aucune nouvelle information.
- DYN+SWAP, même courbe : **324 / 1 764 = 18,37 %** des états stables du produit individuel sont atteignables ; 54 états minimaux Mealy, contre 144 avec entrées indépendantes. Les quatre couples de fermetures restent possibles, mais les états historiques sont fortement contraints. DYN+FIX2 : 90/252 (35,71 %) ; DYN+FIX4 : 216/588 (36,73 %).
- Entrées indépendantes : toutes paires stables individuelles atteignables dans ces quatre produits. États totaux moins nombreux que produit nominal des états accessibles incluant phases transitoires: horloge d'avancement commune même avec bits indépendants. Minimalité ici est pour **les deux sorties futures étiquetées**, pas pour la description historique complète.

## Justification

BFS explore toutes les transitions à partir de l'état initial et ne s'arrête qu'à fermeture sous l'alphabet. Tout état accessible est alors découvert par induction sur longueur de mot. Pour le raffinement, partition initiale unique ; la partition au tour k distingue les traces de sorties sur continuations de longueur≤k (induction). Si stable, elle est une congruence, identités de sorties pour toute continuation ; deux classes distinctes ont déjà été distinguées à longueur finie. Le nombre de classes accessibles est donc le nombre minimal d'états du transducteur Mealy pour ce comportement. Aucun test de prix.

## Implication TRAME

Enchevêtrer de nombreuses grammaires sur une courbe peut produire beaucoup de colonnes tout en restant dans un sous-espace fortement contraint. Calculer états accessibles sur alphabet légal avant lissage, et comparer à des canaux effectivement différents (puis contrôler leur dépendance réelle). Ne pas traiter 54 états minimaux comme un modèle de prévision, car les étiquettes historiques peuvent être utiles à la direction même si elles sont inutiles aux sorties futures de segmentation. Les couples possibles ne sont ni équiprobables ni indépendants en marché. Aucune nouvelle expérience marché, aucune promotion. 
