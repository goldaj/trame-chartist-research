# J+1 : privilégier les grands mouvements en TRAIN ne réplique pas un gain

Toutes les origines de test sont évaluées (366 et 365), aucune amplitude future utilisée dans les entrées, la sélection ou la pondération du score. Les 1 075 et 1 441 rendements d'apprentissage seulement servent à construire des poids de moyenne 1 par signe. Le témoin randomise les poids dans mois × signe et déplace 990/1 332 d'entre eux. Le contrôle uniformément pondéré reproduit numériquement le correcteur ridge d'origine ; précontrôle UTC et vérification de l'étiquette par les clôtures TRAIN passent.

| BA | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Correcteur uniforme | 58,804 % | 54,053 % |
| Plus de poids aux grands mouvements | 59,127 % | 54,320 % |
| Plus de poids aux petits mouvements | 59,278 % | 54,012 % |
| Poids permutés | 57,192 % | 55,163 % |

Le meilleur point 2020 vient du **poids inverse** à l'hypothèse, +2,626 points face à TWIN ([+0,537 ; +5,034]) mais seulement +0,474 face au correcteur uniforme ([−0,793 ; +2,114]). En 2021, cette même branche perd 1,685 point sur TWIN, et le témoin permuté fait mieux que les deux pondérations orientées. Le Brier est plus faible face à TWIN pour les deux variantes dans les deux plis, sans amélioration directionnelle répliquée. Pas d'alerte de seuil ni ouverture de la réserve. [Protocole](PROTOCOL.md), [métriques](metrics.json), rejeu après contrôle UTC `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-D1-volume-phase/check.py>`.