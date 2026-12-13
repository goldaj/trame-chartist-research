# VALID · Un vrai 61 % ne se démontre pas aussi vite qu’un vrai 64 %

[Protocole](PROTOCOL.md) préalable ; aucune donnée de marché ouverte. Taille indicative pour 80 % de puissance de confirmation par borne unilatérale à 95 %, deux classes équilibrées.

| Performance vraie supposée | N indépendant | N, variance ×2 | N, variance ×4 |
|---|---:|---:|---:|
| 61 % | 14 795 | 29 589 | 59 177 |
| 62 % | 3 687 | 7 373 | 14 746 |
| 64 % | 915 | 1 830 | 3 659 |

Dans la simulation IID, sur 20 000 tirages à chacun des trois N : 80,13 %, 80,49 % et 79,42 % de confirmation sous l'alternative ; 4,91 %, 5,14 % et 4,84 % lorsque la vraie performance vaut 60 %. À 40/60 côté prévalence, N à 62 % sous indépendance passe de 3 687 à 3 841. À 62 %, le cas IID représente environ 154 jours calendaires à H+1 sans trous, contre 10,1 ans à J+1, et environ le double avec la variance ×2. À 64 %, environ 38 jours H+1 contre 2,5 ans J+1 sous indépendance.

Ce calcul ne fixe pas une durée réelle et ne suppose aucun gain observé. Il ignore les changements de régime, l'arrêt opportuniste et la sélection de candidats ; les chiffres optent pour une classe équilibrée et des rappels égaux, pas pour un modèle de marché attesté. À J+1 en particulier, mieux vaut viser une marge au-dessus de 60 % lors de l'exploration, puis définir séparément le protocole indépendant et la puissance adaptée à la dépendance temporelle. Le seuil officiel, le bootstrap par blocs et la réserve fermée restent inchangés. Rejouer : `OPENBLAS_NUM_THREADS=1 python run.py`.
