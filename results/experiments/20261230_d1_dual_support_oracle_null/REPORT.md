# Grammaire J+1 : null d'oracle sur double soutien

**Résultat négatif.** Aucun des 24 plafonds bénéficiant des réponses ne dépasse 60 %. Les quatre plafonds récents sont exactement LAST. Le contrôle conditionnel écarte une hypothèse de capacité, pas toutes les formes de prédiction.

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](results.json) · [Parent](../20261230_d1_boundary_amplitude_contrast/REPORT.md)

120/120 objets de score parent identiques (BA, comparaisons, soutiens, plafonds), 19 683 fixtures, 116 préfixes et contrôles de marges à chaque rotation. Deux exécutions V8, 16026 et 17078 ms, identiques ; FNV-1a 64 bits du JSON complet 59d2d4d64916e85a. 24 plafonds réels, 4 776 rotations diagnostiques.

| Période | Partition | BA causale | Double soutien | Plafond réel | Médiane nul | Q95 nul | Max nul | ≥ réel /199 | ≥60 /199 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | END-AMP | 45,899 % | 365 | 58,535 % | 56,889 % | 59,185 % | 61,012 % | 19 | 4 |
| 2015 | MID-AMP | 44,059 % | 354 | 54,611 % | 54,611 % | 56,144 % | 57,519 % | 199 | 0 |
| 2015 | FLUX-AMPMAG | 49,459 % | 310 | 59,846 % | 58,936 % | 61,160 % | 62,323 % | 41 | 36 |
| 2015 | AMP-PAIR | 48,894 % | 346 | 57,004 % | 56,858 % | 58,895 % | 61,592 % | 93 | 2 |
| 2016 | END-AMP | 45,348 % | 366 | 55,385 % | 55,668 % | 58,736 % | 60,311 % | 118 | 2 |
| 2016 | MID-AMP | 46,932 % | 345 | 53,278 % | 51,813 % | 54,533 % | 56,071 % | 31 | 0 |
| 2016 | FLUX-AMPMAG | 47,509 % | 344 | 56,886 % | 57,436 % | 59,963 % | 60,723 % | 134 | 9 |
| 2016 | AMP-PAIR | 50,678 % | 348 | 55,128 % | 54,496 % | 57,811 % | 60,156 % | 67 | 1 |
| 2017 | END-AMP | 52,282 % | 365 | 54,831 % | 55,399 % | 57,611 % | 62,019 % | 129 | 2 |
| 2017 | MID-AMP | 50,023 % | 356 | 53,403 % | 53,403 % | 55,706 % | 57,702 % | 199 | 0 |
| 2017 | FLUX-AMPMAG | 45,923 % | 306 | 57,899 % | 57,350 % | 60,037 % | 61,480 % | 64 | 11 |
| 2017 | AMP-PAIR | 49,488 % | 365 | 54,411 % | 55,645 % | 58,286 % | 59,824 % | 162 | 0 |
| 2018 | END-AMP | 48,875 % | 365 | 55,632 % | 56,591 % | 58,694 % | 60,750 % | 199 | 1 |
| 2018 | MID-AMP | 53,772 % | 356 | 55,632 % | 55,632 % | 57,072 % | 58,051 % | 199 | 0 |
| 2018 | FLUX-AMPMAG | 46,677 % | 339 | 56,633 % | 57,835 % | 59,817 % | 61,619 % | 168 | 6 |
| 2018 | AMP-PAIR | 49,233 % | 365 | 55,632 % | 56,680 % | 59,248 % | 60,349 % | 199 | 3 |
| 2019 | END-AMP | 56,138 % | 365 | 56,439 % | 54,925 % | 58,237 % | 60,909 % | 47 | 1 |
| 2019 | MID-AMP | 54,134 % | 344 | 55,459 % | 51,471 % | 54,213 % | 56,007 % | 1 | 0 |
| 2019 | FLUX-AMPMAG | 49,712 % | 347 | 59,233 % | 55,677 % | 58,485 % | 59,713 % | 3 | 0 |
| 2019 | AMP-PAIR | 51,806 % | 365 | 55,725 % | 54,628 % | 57,206 % | 60,145 % | 45 | 1 |
| 2020–21 | END-AMP | 51,442 % | 731 | 57,362 % | 57,362 % | 58,235 % | 59,310 % | 199 | 0 |
| 2020–21 | MID-AMP | 53,480 % | 711 | 57,362 % | 57,362 % | 57,362 % | 57,540 % | 199 | 0 |
| 2020–21 | FLUX-AMPMAG | 50,464 % | 689 | 57,362 % | 57,926 % | 59,396 % | 60,019 % | 199 | 1 |
| 2020–21 | AMP-PAIR | 52,459 % | 687 | 57,362 % | 57,362 % | 58,505 % | 59,522 % | 199 | 0 |

## Décision

- En 2020–21, les quatre plafonds égaux à LAST 57,362 %, contre des scores causaux 50,464–53,480 %. END-AMP a double soutien complet 731/731 : le manque de soutien n'explique pas l'échec. 796/796 rotations ≥ réel ; FLUX-AMPMAG a même une rotation à 60,019 %. Le contrôle conserve strictement la BA LAST et les effectifs par classe et strate.
- En 2019, MID-AMP (plafond 55,459 %, 1/199 nul ≥ réel) et FLUX-AMPMAG (59,233 %, 3/199) dépassent le Q95 descriptif local. Mais leurs scores causaux 54,134 % et 49,712 % ne traduisent pas cette séparation en règle apprise ; les deux plafonds retombent à LAST en 2020–21.
- Plafond maximal 59,846 % pour FLUX-AMPMAG 2015, 41/199 rotations au moins aussi hautes, 36/199 à 60 %. Au total, 80/4 776 nulls ≥60 %, 0/24 plafonds réels ≥60 %. Pas de test de significativité corrigé (les rotations maintiennent les marges mais pas la dépendance temporelle globale).
- Distinguer capacité rétrospective, transport et sélection causale. Rien ne motive une nouvelle grille d'amplitude à partir des réponses déjà connues. Comparer les prochaines familles à un null persistant le soutien et LAST, sans retuning ni ouverture de réserve.

**Comptage :** 120 rejeux + 24 plafonds diagnostiques + 4 776 rotations = 4 920 évaluations/rejeux ; zéro nouvelle stratégie prédictive.
