# Une seule ambiguïté peut désynchroniser toute la suite

[Protocole](PROTOCOL.md) · [Code](check.js). **4 096 chaînes** de 12 arêtes et **49 152** perturbations d'une arête. Zéro modification avant l'arête perturbée : le parseur est causal dans ce contrôle. Mais sur une chaîne entièrement éligible, supprimer la première arête bascule des paires paires aux impaires : **12 positions de frontière** changent, la dernière à distance **11** de la perturbation. Les deux chaînes ferment six paires chacune : **la même cadence peut masquer une désynchronisation complète**.

- Sans réarmement fixe : **1 422/49 152** perturbations changent au moins une frontière à distance ≥4, sur cette grille.
- Réarmement tous les quatre lobes : distance maximale **2**, au plus **3** positions de frontière modifiées. Mais interdire de franchir les blocs réduit le nombre de paires sur **2 285/4 096** chaînes intactes, de 0,736 paire en moyenne et jusqu'à trois.

La stabilité existe au prix d'une perte de couverture. Un contrôle de marché pourrait comparer un réarmement lié à une rupture vraiment observable, un réarmement périodique de fréquence appariée et le parseur de référence, en mesurant la persistance des positions et pas simplement le nombre de fermetures. Ces fréquences sont celles d'une fixture, pas une estimation de marché ni un résultat prédictif. Aucun score ni ouverture de réserve.