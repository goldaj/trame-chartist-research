# H1-108 · SEQUENCE : huit tokens ordonnés ne battent pas le token CUT seul

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/aadcc4a957d4003495dcccf7f85664632d879ceb/research/s3r_exotic/PROTOCOL_108_SEQUENCE.md), [scores et courbes internes](metrics.json), [chronométrage](timing.json), [outil](../../../research/s3r_exotic/sequence.py). La convolution courte à porte s'inspire d'un mécanisme décrit dans le [rapport LFM3](https://arxiv.org/html/2612.00514v1), sans réutiliser son modèle, ses poids ni ses benchmarks texte. Même cible et 43 800 origines de 2017–21 ; coupure interne TRAIN avec embargo de 28 h, checkpoint choisi sur validation interne uniquement.

| Bras | Paramètres réseau | Précision équilibrée | Brier | Temps cumulé* |
|---|---:|---:|---:|---:|
| conv | 2273 | 55.1782 % | 0.2466488 | 5.4 s |
| flat | 1489 | 55.2401 % | 0.2465581 | 1.7 s |
| ridge | — | 55.7143 % | 0.2456420 | — |
| ridgeflat | — | 55.3694 % | 0.2457496 | — |
| rotation | 2273 | 55.1885 % | 0.2466486 | 5.4 s |
| terminal | 801 | 55.4909 % | 0.2458544 | 1.3 s |

\* Temps mur des dix fits de chaque réseau à un thread CPU, premier passage, hors construction des tokens. Les comparaisons entre architectures ont un budget d'optimisation fixé mais des tailles de réseaux différentes. Le conv et son témoin de rotation ont exactement la même taille.

Le conv ordonné produit **55,1782 %** contre **55,1885 %** pour les sept tokens antérieurs permutés (−0,010 point, IC mensuel 95 % −0,243 à +0,223 point), **55,2401 %** pour le MLP aplati et **55,4909 %** pour son témoin MLP terminal seul. CUT Ridge reste à **55,7143 %** ; son analogue à huit tokens aplatis fait 55,3694 %. Aucun des quatre contrastes n'atteint le critère annoncé. Ce pilote ne démontre ni l'utilité de l'ordre court ni l'avantage du décodeur convolutionnel. Il ne teste pas l'attention ni le tri-hybride complet.

Pour le conv ordonné, la validation retient 16/64/192 mises à jour dans 2/5/3 des dix ajustements. Entre 64 et 192, la perte TRAIN baisse dans 8/10, mais la perte de validation seulement dans 5/10. Ce diagnostic éclaire le choix d'arrêt, sans attribuer toutes les différences de score au surapprentissage.

CPU Torch 2.10.0+cpu, NumPy 2.3.5, empreintes H1/M1 et résultats annuels. Contrôles de continuité, causalité, conservation du terminal sous rotation et sélection indépendante des cibles SCORE. Une première fixture synthétique n'avait pas laissé l'embargo extérieur ; elle s'est arrêtée avant toute lecture de la série, et a été corrigée sans modifier le protocole. Deux exécutions complètes ont donné les mêmes métriques et sorties privées. Rejouer CUT-54 au préalable, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.sequence --manifest input-manifest.json --out exotic108`. Aucune réserve ni valeur par cas publiée.
