# Sélection honnête globale de profondeur — H+1

**Verdict : zéro profondeur sélectionnée sur B.** 20 évaluations, 515 vérifications synthétiques, 16 SHA-256 natifs vérifiés. [Protocole](PROTOCOL.md) gelé dans `aa642d9d6ac855c1e1168d09e756531349985454`, [code](run.py), [agrégats](metrics.json). TRAIN 2018 8726 origines, A5817 / B2909. 

| Profondeur | Feuilles | Flips B | ΔBA B pp | Δ brut pp | borne 1,25 % pp |
|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 0 | 0.000 | 0.000 | 0.000 |
| 2 | 8 | 0 | 0.000 | 0.000 | 0.000 |
| 4 | 32 | 226 | -0.276 | -0.413 | -1.271 |
| 8 | 359 | 886 | -3.725 | -3.644 | -6.144 |

| DEV | N | LAST-FULL BA % | profondeur 4 BA % | profondeur 8 BA % | SELECTED BA % | REFIT BA % |
|---|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 1430 | 55.122 | 54.522 | 52.747 | 55.122 | 55.122 |
| 2019NovDec | 1430 | 56.861 | 55.494 | 52.012 | 56.861 | 56.861 |

Les profondeurs 1 et 2 modifient la structure mais pas les décisions sur B ni sur les 2860 heures DEV. La profondeur 4 perd 12 prédictions nettes sur B, la profondeur 8 en perd 106 ; aucune n'est retenue. Sur DEV, profondeur 4 perd 13/21 correctes nettes et profondeur 8 perd 30/68. SELECTED et REFIT reproduisent exactement LAST. Contrairement à J+1 où profondeur 8 gagnait nominalement en B dans six fenêtres, ici l'échec est aussi nominal (−3,725 pp). Le contrôle autorise des changements impurs, contrairement au Pareto local précédent ; ce résultat n'est donc pas une conséquence mécanique de pureté. Les périodes réutilisées ne sont pas indépendantes et le bootstrap est descriptif. Aucun 60 % confirmé, aucune promotion, CUT non apparié, réserve fermée.
