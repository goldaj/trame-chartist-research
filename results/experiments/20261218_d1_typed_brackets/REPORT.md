# TRAME J+1 : grammaire de parenthèses typées

**Pas de promotion.** Chaque variation horaire du dernier jour achevé ouvre un symbole ; une variation de signe opposé ne ferme le dernier symbole qu’à amplitude de même classe. Les classes « petite / grande » sont gelées à partir de TRAIN (seuil médian ≈0,31 % en rendement logarithmique absolu). Ce décodage distingue des ordres au même inventaire de signes et d’amplitudes. Le porteur de score reste le logit TWIN en offset dans les trois variantes de fermeture et le témoin statique.

| Variante | 2020 | 2021 | Pool |
|---|---:|---:|---:|
| TWIN gelé | 56,65 % | 55,70 % | **56,32 %** |
| TWIN + inventaire statique | 54,56 % | 55,68 % | 55,06 % |
| TWIN + inventaire + fermeture typée | 51,85 % | 53,44 % | 52,50 % |
| TWIN + inventaire + fermeture sans type | 52,39 % | 51,26 % | 51,75 % |
| TWIN + inventaire + type, ordre permuté | 54,86 % | 55,42 % | 55,13 % |

Échantillon : 1 092 jours TRAIN (2017–2019), 731 jours MONITOR (2020/21), trois premières dates historiques sans recul écartées. Identification du label vérifiée pour tous les jours MONITOR. La fermeture typée fait **61 corrections et 90 erreurs** face à TWIN, soit **−3,815 points** (IC 95 % par semaines, **[−7,216 ; −0,612]**). Même face au seul inventaire statique, elle perd 2,556 points (IC **[−5,108 ; −0,131]**). La structure chronologique testée fait moins bien que son propre témoin à ordre permuté : aucun motif pour la retuner sur le même lot.

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). Exécution dot cloud, un processus CPU : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <racine-des-années-minute> <banque-TWIN-gelée>`. Aucune réserve 2022–2026, action de marché ou donnée privée publiée. Aucun progrès confirmé vers 60 %.
