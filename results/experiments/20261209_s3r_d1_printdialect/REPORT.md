# D1-765 · PRINTDIALECT

**La densité de cotation de la veille ne fait pas alterner entre 1 et 5 minutes.** Le test gèle les deux lectures de ROLEBRAID. Il choisit une résolution d’après la part de minutes à volume positif de la veille, connue avant l’observation des nouvelles courbes. Seuil de **74,34 %**, médiane sur 268 dates communes 2013–14. Les deux décodeurs sont entraînés dans cette même période, puis comparés sur 280 dates internes 2015–16 (pronostic autonome, intercept commun ; aucun score TWIN interne supposé). Le choix et le seuil restent fixes en MONITOR.

| Régime interne | Dates | Brier autonome M1 | Brier autonome 5 min |
|---|---:|---:|---:|
| Activité faible | 181 | 0,248407 | 0,247201 |
| Activité élevée | 99 | 0,246633 | 0,245343 |

Le même bras **5 min** gagne dans les deux régimes. Sur **677 jours appariés** de MONITOR, il n'y a **aucune bascule** entre résolutions, et lire le contexte un jour plus tôt donne exactement les mêmes décisions. Décodeurs réentraînés sur **557** fermetures communes de 2013–16 avant embargo.

| Lecture | BA sur les 1 826 dates |
|---|---:|
| TWIN | 54,521 % |
| Sélecteur gelé = 5 min | 54,495 % |
| Minute constante | 53,546 % |
| Moyenne des deux | 53,978 % |

Sur les 677 jours appariés, **54,374 %** contre **54,462 %** TWIN (−0,089 point, IC mensuel [−2,094 ; +1,833]). Ailleurs, toutes les lignes conservent TWIN. La route corrige 22 décisions et en dégrade 22. Le concept de grammaire dynamique reste ouvert : **ce** contexte préexistant ne justifie pas une alternance. Cible BTC/USD inchangée, pas de nouveau mécanisme de découpage, aucun ordre, réserve 2022–26 fermée.

[Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/printdialect_d1_765.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/printdialect_d1_765.py <sortie>`.
