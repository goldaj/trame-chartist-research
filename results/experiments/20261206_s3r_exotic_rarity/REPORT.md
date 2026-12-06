# H1-83 · RARITY

**55,707 % de précision équilibrée contre 55,714 % pour CUT**. La rareté conditionnelle des mots de trois heures bat la fréquence marginale, mais pas la référence. Même 43 800 origines, cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT | 55,714 % | 0,245642 |
| RARITY | 55,707 % | 0,245652 |
| Fréquence marginale | 55,632 % | 0,245657 |
| Contexte distant | 55,644 % | 0,245660 |
| Frugal, contraste conditionnel seul | 55,695 % | 0,245639 |

RARITY – CUT : −0,008 point, IC mensuel apparié 95 % −0,088 à +0,075 point (3/5 années). RARITY – marginal : +0,074 point (+0,020 à +0,131; 4/5); borne corrigée +0,016 point. RARITY – contexte distant : +0,062 point (+0,004 à +0,119; 4/5); borne corrigée −0,001 point. Le critère conjoint ne passe pas.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_83_RARITY.md) : `57d768655ebaea2322eb093cf54c58d67dcdeafe`. Tests synthétiques : fenêtre causale, contexte uniforme, miroir du contraste, invariance à un changement hors TRAIN dans le dictionnaire, et contrôles de fermeture hérités. Le premier lancement s’est interrompu sur une référence de télémétrie héritée non définie, avant tout fichier résultat. La suppression de cette référence n’a changé ni les entrées, ni le modèle, ni le protocole. Les deux exécutions suivantes ont donné des JSON et NPZ privés identiques octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.rarity --manifest input-manifest.json --out exotic83`. Aucun prix ou cas unitaire publié.

**Suite** : tester un alphabet relatif au signe de la tendance passée. Distinguer la forme conservée par réflexion et sa polarité, au lieu de multiplier les tables de fréquences sur signes absolus.
