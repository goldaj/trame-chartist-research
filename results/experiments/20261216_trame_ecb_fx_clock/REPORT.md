# TRAME — Horloge de publication BCE EUR/USD

16 décembre 2026. **Qualification de source uniquement, pas de backtest.** Aucun fichier BTC, entraînement, signal ni période de réserve utilisé.

**Protocole borné.** Comparer le dernier jour et le premier jour du changement du 1er juillet 2016, puis deux sentinelles heure d'été/heure d'hiver. Contrôles d'accès séparés : 4 juillet, 31 octobre et 26 décembre 2016. Une date dans un PDF ou dans une série ne sert jamais de preuve de réception. Ne publier ni les valeurs du taux ni de nouvelles données de marché.

La [décision BCE de décembre 2015](https://www.ecb.europa.eu/press/pr/date/2015/html/pr151207.en.html) décale la mise en ligne nominale de 14 h 30 vers 16 h à partir du 1er juillet. Le [compte rendu BCE de février 2016](https://www.ecb.europa.eu/paym/groups/pdf/fxcg/2016/0218/2016-02-18_summary.pdf) précise que l'heure locale suit CET/CEST. Le [compte rendu de novembre 2016](https://www.ecb.europa.eu/paym/groups/pdf/fxcg/2016/1123/2016-11-23_FXCG_summary.pdf) confirme la mise en œuvre. Le taux de référence est une observation distincte du fixing Fed H.10 étudié précédemment ; il ne représente pas une cotation exécutable ni une surprise macro indépendante.

| PDF daté et lisible | Publication nominale UTC | Première origine H+1 **avec marge de 60 min**, UTC |
|---|---:|---:|
| [30 juin 2016](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2016/06/20160630.pdf) | 12 h 30 | 14 h |
| [1er juillet 2016](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2016/07/20160701.pdf) | 14 h | 15 h |
| [28 octobre 2016](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2016/10/20161028.pdf) | 14 h | 15 h |
| [31 décembre 2021](https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2021/12/20211231.pdf) | 15 h | 16 h |

Marge d'ingestion proposée, **pas** une garantie d'heure effective : ajouter 60 min, puis arrondir à l'origine horaire suivante ou égale. Le joint à minuit UTC est de 12 h 30 à 15 h en avance sur l'horaire nominal de ces quatre cas. Les pages du 4 juillet, du 31 octobre et du 26 décembre n'ont pas été accessibles via le navigateur de recherche : ce constat seul ne prouve ni clôture TARGET ni absence de publication. Les quatre PDF sont consultables aujourd'hui mais ne fournissent ni historique de correction ni horodatage de réception initiale. En l'état : ni réalisation disponible à la minute, ni série complète en temps réel admise. Avant test, établir la couverture des publications et des corrections sur la période pré-2022, puis comparer au témoin de fraîcheur et à une cotation FX strictement antérieure ; ne pas retenir un gain obtenu uniquement à l'heure nominale.
