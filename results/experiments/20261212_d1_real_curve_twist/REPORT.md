# J+1 — Les états de la courbe réelle ne battent pas leurs deux signes simples

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). TWIN reproduit à **54,521 %** sur 1 826 vraies clôtures UTC. Pilote sur 184 jours de juillet à décembre 2021, 182 couverts (124 éditions), deux en repli pour éviter la rupture y compris dans le témoin un relevé plus ancien. TRAIN 153 jours et 106 éditions. Sur les 182 dates d'extension, 95 mouvements parallèles, **41 torsions**, 46 autres (au moins un plat). Ce sont des occurrences journalières, pas des annonces indépendantes.

| Bras | BA | Δ BA vs TWIN (IC95 % mensuel) | Brier | Réparées / ajoutées |
|---|---:|---:|---:|---:|
| TWIN | 54,477 % | — | 0,250320 | — |
| Token parallèle / torsion | 49,982 % | −4,494 [−12,042 ; +2,540] pt | 0,252584 | 17 / 25 |
| Deux variations en pb | 52,898 % | −1,579 [−6,663 ; +3,336] pt | 0,250608 | 13 / 16 |
| Deux signes simples | 52,229 % | −2,247 [−7,198 ; +1,455] pts | 0,251409 | 16 / 20 |
| Token retardé d'un relevé | 44,684 % | −9,793 [−13,618 ; −6,207] pts | 0,254085 | 2 / 20 |

Le token fait mieux que son propre témoin retardé en descriptif mais moins bien que les signes et valeurs brutes. Avec six mois de blocs, aucun gain estimé ; ne pas retenir une nouvelle grammaire sur ces scores, ni conclure contre toute information de taux réels. Étude pré-2022, vérifications de la causalité, du cas construit et des empreintes. Rejeu avec les mêmes XML et le même `twin_input.py` que [l'essai précédent](../20261212_d1_spf_tips_factor/REPORT.md), depuis la racine des entrées gelées : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py DOSSIER_XML`. Aucun prix, cas individuel ou résultat réservé publié.