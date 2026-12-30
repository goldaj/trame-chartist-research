# H1 natif : contrôle du plafond à double soutien

**Résultat négatif.** Même avec les réponses, aucune des quatre partitions d'amplitude à support complet n'atteint 60 %, ni ne dépasse le Q95 du témoin à marges LAST constantes.

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](results.json) · [Parent](../20261230_h1_native_boundary_amplitude_contrast/REPORT.md)

36/36 BA, soutiens et plafonds du parent identiques ; 16 SHA, 19 683 fixtures,364 préfixes. Deux exécutions 10,874/10,855 s exactement identiques ; SHA-256 du résultat complet cf3bbc058a0f4af0724fca4be8d601e757a3af6d05e8a81fc570bce023795c9d. 8 plafonds et 1 592 nulls, contrôle des marges à chaque rotation.

| Fenêtre | Partition | BA | Plafond réel | Médiane nul | Q95 nul | Max nul | ≥ réel /199 | ≥60 /199 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | END-AMP | 54,954 % | 55,111 % | 55,001 % | 55,861 % | 56,925 % | 87 | 0 |
| 2019AugSep | MID-AMP | 54,954 % | 55,112 % | 55,140 % | 55,684 % | 55,974 % | 121 | 0 |
| 2019AugSep | FLUX-AMPMAG | 54,954 % | 56,656 % | 55,977 % | 57,030 % | 57,708 % | 30 | 0 |
| 2019AugSep | AMP-PAIR | 54,954 % | 54,954 % | 55,095 % | 56,229 % | 56,840 % | 199 | 0 |
| 2019NovDec | END-AMP | 57,019 % | 57,019 % | 57,019 % | 57,466 % | 58,090 % | 199 | 0 |
| 2019NovDec | MID-AMP | 57,019 % | 57,258 % | 57,154 % | 57,692 % | 57,995 % | 81 | 0 |
| 2019NovDec | FLUX-AMPMAG | 57,019 % | 57,740 % | 57,386 % | 58,162 % | 58,854 % | 38 | 0 |
| 2019NovDec | AMP-PAIR | 57,019 % | 57,081 % | 57,019 % | 57,681 % | 58,371 % | 80 | 0 |

## Décision

- Support double intégral sur les huit partitions/fenêtres (1 335/1 335). Les strates non soutenues sont vides ; marges de classes conservées au sein des deux sous-séquences LAST0/1 (636/699 et657/678). Le manque de support ne peut donc pas expliquer cette limite.
- Toutes les décisions réelles restent exactement LAST ajusté (54,954 puis57,019 %). FLUX-AMPMAG a la meilleure capacité 56,656 puis57,740 %, mais 30/199 et38/199 rotations atteignent ces plafonds ; Q95 57,030 et58,162 %. Pas de séparation descriptive au seuil choisi.
- 0/8 plafonds réels et 0/1 592 rotations atteignent 60 %. Maximum nul 58,854 % (FLUX-AMPMAG seconde fenêtre). Aucun gain d'amplitude établi ; le plafond du vote fixe est insuffisant.
- Les rotations ne préservent pas exactement les corrélations entre les strates. Pas de p-value ni prévision, pas de réutilisation des labels de test en sélection. Ne pas relancer une grille d'amplitude à partir des réponses déjà connues. Comparer les prochaines informations causales aux nulls compatibles avec leur soutien, puis aux références figées.

Comptage : 36 rejeux +8 plafonds +1 592 rotations =1 636 évaluations/rejeux, zéro nouveau modèle.
