# Identifiabilité du rapport étendue-volume à marges fixées
Protocole b1e02db1709b425bd29f4a93c1137c974d7f3578. **12 870 histogrammes de paires, 115 830 comparaisons exactes et autant de vérifications d'échelle**, 18 225 groupes de marges×paire actuelle. Niveaux synthétiques positifs {1,2,4}, huit paires historiques, neuf paires actuelles. Aucun marché.

| État courant (R,V) par rapport aux médianes marginales | Groupes | Ambigus pour Q | % descriptif des groupes |
|---|---:|---:|---:|
| 0,0 | 7396 | 1420 | 19.200 |
| 0,1 | 4214 | 43 | 1.020 |
| 1,0 | 4214 | 413 | 9.801 |
| 1,1 | 2401 | 632 | 26.322 |

**2 508/18 225 groupes (13,761 % descriptifs)** permettent les deux états Q selon le couplage des paires, même lorsque les deux histogrammes marginaux complets et la paire actuelle sont fixés. Les huit combinaisons R,V,Q sont réalisables dans ce domaine. Ce taux est une proportion combinatoire de groupes équipondérés, pas une fréquence de marché.
 
Contre-exemple concret : historiques des huit paires (r,v)
- A : (2,4), cinq fois (4,2), deux fois (4,4).
- B : (2,2), quatre fois (4,2), trois fois (4,4).
 
Marges identiques : r=(2,4×7), v=(2×5,4×3). Paire actuelle (2,1) ⇒ R=0, V=0 des deux côtés. Le rapport actuel vaut 2. Sa médiane passée vaut 2 pour A et 1,5 pour B : Q=0 (égalité) puis Q=1. Les marginales ne déterminent donc pas l'état du rapport. En particulier, le rapport de médianes des deux marginales est identique dans les deux cas, distinct de la médiane des rapports dans B.
 
La constatation négative des essais BTC et pairs n'était pas due à une identité exacte entre les deux tests médians et le ratio. Elle n'établit pas non plus une impossibilité de prédiction : un champ mathématiquement distinct n'est pas nécessairement informatif sur la cible. Aucune réestimation de marché, pas de promotion. Reproduction `node run.js`.
