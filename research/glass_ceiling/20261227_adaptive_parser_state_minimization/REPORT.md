# États accessibles et minimisation de l'automate adaptatif

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/06e61b36056c9dcb9c6858779b1bd0643680b1e7/research/glass_ceiling/20261227_adaptive_parser_state_minimization/PROTOCOL.md). DYN/SWAP : BFS de l'automate fini, test de 8191 mots par mode (longueur ≤12), raffinement de partition jusqu'à stabilité, 66 paires de classes distinguées par mode, aucun marché. Fixtures PASS.

| Mode | États accessibles, initial inclus | L=0 non initiaux | L>0 | Projection sans L | États minimaux Mealy |
|---|---:|---:|---:|---:|---:|
| DYN | 49 | 6 | 42 | 15 | 12 |
| SWAP | 49 | 6 | 42 | 15 | 12 |

**Les 42 cellules TRAIN observées en J+1 et H+1 couvrent toutes les cellules accessibles après la première fermeture.** Ce n'est pas une carence de couverture globale de l'alphabet stable ; les 38 autres cellules nominales ne sont jamais accessibles à ces origines. Explication : L ne peut valoir que 2,3,4 après fermeture ; pour chacun, âge 0 impose q=r (DYN) ou q=1−r (SWAP), deux états, tandis que âges 1,2,3 admettent quatre couples q/r, soit 14×3=42. BFS vérifie que tous sont atteignables. L=0 est transitoire, six états non initiaux accessibles et le parseur est sorti de cette phase après quatre bits. Le support des classes futures et les répétitions à l'intérieur des 42 restent des questions distinctes.

## Équivalence de parseurs

Sortie future = (indicateur fermeture, longueur émise, règle du token clos). Oublier L conserve exactement sorties et transitions projetées, de 49 états accessibles à 15 états projetés (inclut initial). L peut cependant rester un champ d'information pour la prédiction de prix ; il est seulement inutile pour la **dynamique des futures frontières**.

Le raffinement identifie 12 états minimaux par mode. À âge0, q n'intervient pas dans la première lecture et l'initial à EQ se comporte comme un état âge0/EQ ; à âge3, la prochaine lecture ferme par plafond indépendamment de q. Les autres informations s'avèrent nécessaires pour reproduire des sorties sur toutes continuations : chacune des 66 paires de classes minimales possède une continuation distinguante, de longueur maximale deux. La congruence garantit les sorties identiques par induction sur continuations pour états d'une même classe ; les témoins distinguants prouvent la non-fusion entre classes. La longueur finie 12 de test des mots n'est pas employée seule comme preuve.

Exemple DYN : initial et état [q=1,a=0,L=2,r=NE] se distinguent par suffixe 00 (EQ ferme, NE ne ferme pas encore). Le test distingue potentiel comportement futur, pas distribution de marché.

## Implication

Ne pas inférer que 42/80 occupées signifient 38 observations manquantes : les origines étudiées ont déjà dépassé la phase initiale. Un alphabet légal stable de 42 états préserverait l'information de l'état original. Une machine de 12 états suffit à produire les mêmes **événements futurs**, mais elle perd des étiquettes historiques dont l'utilité directionnelle doit être testée séparément. Comme le diagnostic du prior projeté mondial, un changement d'alphabet modifie éventuellement le lissage ; contrôler masse de prior à information constante. Aucun ajustement, aucune nouvelle preuve de direction, aucun score marché ni promotion.
