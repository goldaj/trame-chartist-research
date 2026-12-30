# Rangs de volume par phase horaire (H+1)

[Protocole gelé](PROTOCOL.md) · [Code](run.py) · [Agrégats](results.json) · [préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/364f4092d50c89311406321b96634072e5e7792e)

**Aucun gain robuste.** 12 nouveaux scores +48 replays (60 total). 16 SHA, 6 561 fixtures anciennes et 729 nouvelles (invariance affine et permutation des cinq références), 364 préfixes inchangés. Deux exécutions identiques (11,739 s et 10,823 s) SHA-256 d4575eb59878c5a8fc082c7ff19f95b43c699ec617902c3f17fd56d944f86a3e. 48/48 BA parent reproduites.

| Test | n | LAST | COUNT8 | RANK | RANK-SHIFT | ALIGN | ALIGN-SHIFT | SURPRISE | SURPRISE-SHIFT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 1335 | 54,954 | 55,268 | 54,954 | 54,954 | 54,954 | 54,954 | 54,954 | 55,196 |
| 2019NovDec | 1335 | 57,019 | 57,022 | 57,019 | 57,019 | 57,019 | 57,019 | 57,019 | 56,682 |

Les six bras de même heure UTC (trois sur chaque fenêtre) sont alias exact de LAST, malgré 991–1 172 codes différents de SIGNED. Les 12 bras disposent tous de 1 335/1 335 origines à double appui. Le seul mouvement provient de SURPRISE-SHIFT : 55,196 % vs LAST 54,954 en août–septembre, 14R/12D (réparations seulement classe1 et dommages classe0), borne −0,399 pt contre LAST, −0,781 COUNT8. En novembre–décembre il descend à 56,682 vs LAST57,019,12R/17D,b−0,911 LAST et −0,970 COUNT8. Les autres témoins déphasés sont alias LAST.

Le meilleur plafond dual est 58,921 % pour SURPRISE même heure en novembre–décembre ; BA réelle 57,019 %. Le test montre que la normalisation horaire change les mots et le plafond rétrospectif mais pas les décisions apprises. Les témoins déphasés utilisent des références 12 h plus récentes, pas une permutation stricte ; impossible d'attribuer leur petit écart au cycle horaire seul. 10/12 alias LAST, 0 bornes positives LAST/COUNT ou les deux, aucun score ou plafond dual ≥60 %. Aucun retuning ni promotion ; réserve intacte.
