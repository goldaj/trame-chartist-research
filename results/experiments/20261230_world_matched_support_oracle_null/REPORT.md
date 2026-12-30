# Plafond sur soutien constant : rotations conditionnelles J+1

**Résultat négatif sur BTC.** Une seule des 32 partitions réelles atteint 60 % même avec le choix de vote rétrospectif (XRP 2019). Elle n'est pas exceptionnelle dans le témoin à marges équivalentes. Aucun nouveau modèle entraîné ou promu, réserve fermée.

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](results.json) · [Parent](../20261230_world_boundary_amplitude_contrast/REPORT.md)

Contrôle : 16 SHA, 6 561 fixtures, 188 préfixes, 152/152 BA/plafonds/soutiens du parent identiques. Deux exécutions déterministes 6,212 et 6,448 s ; SHA-256 du résultat complet e2500258c896f1d8e9d6ea6fe136f287665ea10a174abcb1f0629213cbb73e22. 6 368 rotations à marges LAST et soutien constantes. L'assertion de conservation des effectifs de classes par strate est testée à chaque rotation.

| Actif | Période | Partition | BA réelle | Soutien | Plafond réel | Médiane null | Q95 null | Max null | ≥ réel /199 | ≥60 /199 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | DIFF-AMP | 45,724 % | 297 | 51,354 % | 51,252 % | 52,897 % | 53,893 % | 92 | 0 |
| BTC | 2019 | RES-AMP | 51,657 % | 285 | 55,791 % | 53,762 % | 56,439 % | 58,417 % | 22 | 0 |
| BTC | 2019 | FLUX-AMPMAG | 52,984 % | 151 | 56,159 % | 54,514 % | 56,159 % | 57,920 % | 11 | 0 |
| BTC | 2019 | JOINT-AMP | 51,041 % | 292 | 54,829 % | 53,148 % | 54,843 % | 56,422 % | 11 | 0 |
| BTC | 2020–21 | DIFF-AMP | 55,422 % | 596 | 57,362 % | 57,362 % | 57,435 % | 57,904 % | 199 | 0 |
| BTC | 2020–21 | RES-AMP | 53,221 % | 567 | 57,362 % | 57,362 % | 58,131 % | 59,121 % | 199 | 0 |
| BTC | 2020–21 | FLUX-AMPMAG | 56,075 % | 317 | 57,362 % | 57,475 % | 58,202 % | 58,949 % | 199 | 0 |
| BTC | 2020–21 | JOINT-AMP | 55,296 % | 587 | 57,362 % | 57,362 % | 57,849 % | 58,401 % | 199 | 0 |
| ETH | 2019 | DIFF-AMP | 51,604 % | 313 | 56,806 % | 56,510 % | 58,245 % | 60,409 % | 83 | 1 |
| ETH | 2019 | RES-AMP | 56,638 % | 330 | 58,578 % | 57,197 % | 59,655 % | 60,752 % | 32 | 5 |
| ETH | 2019 | FLUX-AMPMAG | 54,158 % | 124 | 57,959 % | 57,616 % | 59,262 % | 59,635 % | 71 | 0 |
| ETH | 2019 | JOINT-AMP | 56,567 % | 275 | 58,362 % | 57,116 % | 59,156 % | 60,899 % | 25 | 3 |
| ETH | 2020–21 | DIFF-AMP | 53,417 % | 604 | 55,271 % | 55,271 % | 55,730 % | 57,009 % | 199 | 0 |
| ETH | 2020–21 | RES-AMP | 54,704 % | 659 | 55,271 % | 55,951 % | 57,605 % | 58,604 % | 199 | 0 |
| ETH | 2020–21 | FLUX-AMPMAG | 51,942 % | 175 | 55,657 % | 55,380 % | 56,486 % | 57,150 % | 52 | 0 |
| ETH | 2020–21 | JOINT-AMP | 53,201 % | 521 | 55,271 % | 55,271 % | 55,619 % | 57,001 % | 199 | 0 |
| XRP | 2019 | DIFF-AMP | 56,297 % | 290 | 58,100 % | 58,100 % | 58,100 % | 58,167 % | 199 | 0 |
| XRP | 2019 | RES-AMP | 56,086 % | 271 | 60,339 % | 58,854 % | 60,935 % | 62,036 % | 22 | 23 |
| XRP | 2019 | FLUX-AMPMAG | 58,100 % | 129 | 58,115 % | 58,115 % | 58,137 % | 58,688 % | 199 | 0 |
| XRP | 2019 | JOINT-AMP | 57,104 % | 268 | 58,507 % | 58,100 % | 58,205 % | 59,231 % | 7 | 0 |
| XRP | 2020–21 | DIFF-AMP | 55,409 % | 576 | 56,684 % | 56,684 % | 56,684 % | 56,907 % | 199 | 0 |
| XRP | 2020–21 | RES-AMP | 54,129 % | 535 | 56,684 % | 56,684 % | 57,177 % | 57,725 % | 199 | 0 |
| XRP | 2020–21 | FLUX-AMPMAG | 56,684 % | 254 | 56,773 % | 56,684 % | 57,260 % | 57,596 % | 36 | 0 |
| XRP | 2020–21 | JOINT-AMP | 55,005 % | 521 | 56,684 % | 56,684 % | 56,684 % | 57,475 % | 199 | 0 |
| LTC | 2019 | DIFF-AMP | 51,539 % | 292 | 53,709 % | 53,731 % | 55,653 % | 56,967 % | 199 | 0 |
| LTC | 2019 | RES-AMP | 54,655 % | 295 | 57,207 % | 56,314 % | 58,784 % | 61,562 % | 55 | 2 |
| LTC | 2019 | FLUX-AMPMAG | 50,901 % | 143 | 53,874 % | 53,874 % | 55,616 % | 57,808 % | 119 | 0 |
| LTC | 2019 | JOINT-AMP | 53,423 % | 272 | 54,827 % | 53,731 % | 55,893 % | 57,538 % | 35 | 0 |
| LTC | 2020–21 | DIFF-AMP | 50,901 % | 617 | 53,245 % | 53,245 % | 53,935 % | 54,385 % | 199 | 0 |
| LTC | 2020–21 | RES-AMP | 51,220 % | 583 | 53,787 % | 53,416 % | 54,647 % | 56,203 % | 52 | 0 |
| LTC | 2020–21 | FLUX-AMPMAG | 51,141 % | 291 | 54,764 % | 55,039 % | 56,137 % | 56,621 % | 144 | 0 |
| LTC | 2020–21 | JOINT-AMP | 52,168 % | 558 | 53,245 % | 53,245 % | 53,919 % | 54,913 % | 199 | 0 |

## Interprétation et décision

- BTC 2020–21 : les quatre plafonds sur soutien sont exactement LAST ajusté (57,362 %). Changer la table de vote statique ne permet donc pas d'atteindre 60 %, même avec les réponses. Les 796 rotations de cette fenêtre conservent LAST et le soutien ; 796/796 sont au moins aussi hautes que les plafonds réels. Maximum BTC toutes fenêtres 59,121 % ; aucun des 1 592 nulls BTC à 60 %.
- XRP 2019 RES-AMP : plafond 60,339 % mais BA causale 56,086 %. 22/199 rotations atteignent ou dépassent le plafond réel ; 23/199 atteignent 60 %. Ne pas retenir comme avance.
- XRP 2019 JOINT-AMP : seul plafond strictement au-dessus du quantile descriptif 95 % parmi les 32 comparaisons (58,507 % ; 7/199 ≥ réel), sous 60 % et ne se transporte pas en 2020–21 (plafond exactement LAST). Aucune correction de multiplicité ni null d'échangeabilité temporelle globale : pas une preuve de significativité.
- Sur 6 368 nulls, 34 atteignent 60 % ; un seul plafond réel sur 32 y arrive, hors BTC. Quinze plafonds réels coïncident exactement avec LAST. La partition choisie peut augmenter le plafond par hasard sans fournir une règle détectable.
- Les rotations préservent les marges par strate et la succession circulaire des labels au sein de chaque sous-séquence, pas les corrélations entre strates ni la chronologie de marché. Il s'agit d'un diagnostic de capacité sur réponses connues, pas d'un test prédictif hors échantillon ni d'une preuve d'efficacité. Pas de sélection de cellule, pas d'optimisation après lecture des résultats.
- Compter 152 rejeux existants +32 plafonds diagnostics +6 368 nulls = 6 552 évaluations/rejeux, **zéro nouvelle stratégie**. Poursuivre la recherche de partitions à soutien stable dépassant un témoin conditionnel ET les références causales, indépendamment de ce lot.
