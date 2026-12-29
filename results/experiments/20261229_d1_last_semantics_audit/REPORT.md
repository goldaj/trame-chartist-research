# Audit de LAST : signe brut contre tête ajustée TRAIN

[Préenregistrement](PREREG.md) · [Code](run.js) · [Agrégats](metrics.json). Diagnostic descriptif après l'anomalie du [consensus entre époques](../20261229_d1_cross_era_stable_repairs/AMENDMENT.md), **pas nouveau score prédictif ni promotion**. Deux exécutions identiques (351 et 344 ms), 60 106 fixtures parent, 116 préfixes, 122 500 tableaux d'effectifs (n0,n1 de 1 à 25) vérifiés exactement par produits entiers. Six correspondances LAST ajusté recalculées à <10⁻¹² de BA parent. Aucun accès réserve 2022–26.

## Identité

Soient n0,n1 les effectifs TRAIN par classe, p0,p1 les nombres dont le signe brut est 1. L'ajustement à deux états de LAST utilise la masse pseudo-count 4, soit +2 par état. La décision sur le signe 1 est positive si `D=(p1+2)(n0+4)−(p0+2)(n1+4)>0` ; sur l'état 0 le produit croisé est **−D**. Donc, si D>0, la tête est la persistance brute ; si D<0, son complément exact ; si D=0, elle renvoie 0 sur les deux (règle stricte de départ). Ce n'est pas une grammaire à mémoire structurée, mais un choix de signe appris. La comparaison flottante du parent n'a pas rencontré d'égalité ni d'écart sur ces six fenêtres.

| MONITOR | TRAIN classe0 : signes 0/1 | TRAIN classe1 : signes 0/1 | D | Sortie si entrée 0 puis 1 | BA TRAIN LAST % | BA MONITOR brut % | BA MONITOR LAST % | Décisions différentes |
|---|---:|---:|---:|---|---:|---:|---:|---:|
| 2015–2016 | 130/163 | 162/243 | 5280 | 0→1 | 52,184 | 44,059 | 44,059 | 0/365 |
| 2016–2017 | 240/253 | 253/317 | 12173 | 0→1 | 52,148 | 46,932 | 46,932 | 0/366 |
| 2017–2018 | 315/355 | 355/403 | 936 | 0→1 | 50,091 | 53,403 | 53,403 | 0/365 |
| 2018–2019 | 376/450 | 450/518 | -7744 | 1→0 | 50,484 | 44,368 | 55,632 | 365/365 |
| 2019–2020 | 442/532 | 532/653 | 5664 | 0→1 | 50,243 | 48,995 | 48,995 | 0/365 |
| 2020–2022 | 526/634 | 633/731 | -16836 | 1→0 | 50,531 | 42,638 | 57,362 | 731/731 |

**2018 et 2020–21 : LAST est la négation de la dernière direction, sur 1 096/2 557 cibles MONITOR (42,863 %).** Dans la fenêtre récente, la tête est choisie par une marge TRAIN de seulement +0,531 point vs hasard ; elle réalise pourtant 57,362 % contre 42,638 % pour le signe brut. Le 55,632 % de 2018 est aussi une inversion et non de la persistance. Dans les quatre autres fenêtres, les deux sont identiques. Ce constat est calculé par origine, pas inféré de la seule BA. Le choix du sens est causal, la performance ultérieure est descriptive ; rien ne prédit que cette inversion se maintiendra.

**Conséquence opératoire :** conserver le nom historique LAST pour la tête ajustée et appeler RAW-LAST la persistance brute. Un routeur de corrections doit se comparer à la **prédiction ajustée** de sa référence, et vérifier que les interventions du quorum strict se trouvent dans le quorum lâche. Ne pas comparer des écarts bruts à LAST ajusté en les qualifiant de réparations. Une BA exactement complémentaire à la référence peut être un artefact de l'inversion totale, non une nouvelle information. Ne pas mélanger le modèle CUT/TWIN d'autres pipelines avec ce petit témoin, ni extrapoler à H1 sans vérifier son ajustement. Les 396 scores corrigés de la précédente étude restent inchangés ; aucune nouvelle simulation du compteur global.
