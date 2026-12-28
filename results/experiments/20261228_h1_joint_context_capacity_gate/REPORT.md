# Capacité des tokens enrichis H+1 : le plafond TRAIN apparent

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/80526a608b2b1b80ca1f22d1fad5b38c6625f358/results/experiments/20261228_h1_joint_context_capacity_gate/PROTOCOL.md). 4 alphabets emboîtés, 8 évaluations, 1 000 permutations conditionnelles TRAIN (4 000 calculs de maximum de BA, diagnostics et non backtests), 3969 tables petites contrôlées exhaustivement. Archives natives Bitstamp BTC/USD H1 2018 8 726 TRAIN, 2019 1 430+1 430 DEV. Aucun retuning.

| Alphabet | États possibles/observés TRAIN | Cas TRAIN dans cellules ≤5 | Max BA TRAIN % | Nul médian % | Nul q95 % | Part du gain vs LAST reproduite en médiane | DEV août–sept % | DEV nov.–déc. % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 2/2 | 0 | 56,270 | 56,270 | 56,270 | — | 55,122 | 56,861 |
| WORD8 | 256/256 | 6 | 58,688 | 58,480 | 58,932 | 91,385 % | 54,066 | 53,213 |
| WORD8-AV | 1024/1003 | 975 | 63,977 | 63,949 | 64,436 | 99,635 % | 50,581 | 53,566 |
| WORD8-AVRP | 4096/2584 | 4613 | 71,698 | 71,397 | 71,921 | 98,053 % | 51,352 | 53,357 |

**Enrichir les huit signes avec volume/amplitude/étendue/position fait passer le maximum empirique de 58,688 % à 71,698 %. Mais le nul préserve déjà une médiane de 71,397 % (98,05 % du gain contre LAST)**, et 17,4 % des permutations dépassent le score observé. 4 613/8 726 cas de TRAIN se trouvent dans des cellules de cinq observations au plus, et 185/138 états par origine DEV sont inconnus (repli LAST). Le modèle AV (amplitude/volume) dépasse60 % TRAIN mais nul médian63,949 % contre réel63,977 %, 99,64 % du gain reproduit. Aucun des enrichissements ne dépasse LAST en DEV. AVRP 51,352/53,357 %, −57/−51 correctes nettes, bornes descriptives −6,172/−6,153 pp. 
   
## Ce que ce diagnostic établit (et ne prouve pas)

Pour un alphabet X, la BA empirique maximale parmi toutes les fonctions déterministes sur X est ½Σ_x max(n0x/N0,n1x/N1). Toute table qui choisit la classe de plus grand poids équilibré atteint ce maximum ; égalité/état absent revient à LAST sans gain sur TRAIN. Le résultat est exact dans l'échantillon et ne suppose aucun modèle financier. Augmenter le nombre de cellules d'un alphabet augmente ou maintient ce maximum, même sans signal véritable. Le nul permute les labels au sein de chaque état LAST, préserve exactement classe×LAST et les clés observées, mais ne préserve pas la dynamique séquentielle du marché ni les contraintes des labels qui deviennent les signes suivants ; les proportions de dépassement ne sont pas des p-values de marché. Elles identifient la capacité de mémorisation sous ce nul spécifique, pas une borne théorique de prédictibilité ni une preuve d'absence de signal. Différencier augmentation de capacité sur TRAIN et transport effectif. La mesure de support est importante : 2 118 cellules rares/2 584 occupées pour AVRP.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python run.py <2018-H1-Q1Q2> <Q3> <Q4> <2019-four-months>`, Python/NumPy un thread CPU. Sources vérifiées 16 SHA, pas de prix/poids/prédictions individuels exportés ni d'archive nouvelle. Cohortes exploratoires réutilisées, CUT non apparié. Réserve 2022–26 fermée.
