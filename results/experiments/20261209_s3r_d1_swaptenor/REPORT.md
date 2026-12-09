# D1-709 SWAPTENOR · Les dollars offshore n'ont pas une horloge unique

**Huit tirages, quatre banques centrales, deux dates d'opération et un seul jour de règlement.** Le total de la semaine du 16 au 20 mars 2020 pour le filtre USD est de 162,485 Md$, dont **69,95 % à 84 jours**. Le global masque un écart : 93,65 % du tirage japonais est à 84 jours contre 12,02 % pour la Suisse. Les opérations du 17 représentent **19,89 %** du montant, celles du 18 **80,11 %** ; elles sont toutes réglées le 19. Les dater au règlement les fusionnerait artificiellement.

| Contrepartie Fed | Part du montant de ce lot | 84 jours parmi ses tirages |
|---|---:|---:|
| BCE | 68,98 % | 67,65 % |
| Banque du Japon | 19,89 % | 93,65 % |
| Banque d'Angleterre | 9,51 % | 46,88 % |
| Banque nationale suisse | 1,61 % | 12,02 % |

- [Annonce Fed du 15 mars](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200315c.htm), 21:00 UTC : introduction des opérations à 84 jours, pas résultat des tirages. [Annonce du 20 mars](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200320a.htm), 14:00 UTC : fréquence quotidienne des opérations à 7 jours à compter du **23 mars**, hors fenêtre.
- [Calendrier original Banque du Japon](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2020/rel200316d.pdf) : annonce d'enchère 10:40 JST, résultat attendu vers **11:45 JST (02:45 UTC)** le 17 pour les opérations à 7 et 84 jours ; règlement 19 mars, maturités 26 mars et 11 juin. Les trois dates et les deux durées concordent avec le registre, pas le premier instant de publication constaté. Le `lastUpdated` actuel vaut 09:00:00 en heure non spécifiée sur les huit lignes ; ne pas fusionner cet horaire avec celui du calendrier japonais.
- [Historique officiel BCE des communications](https://www.ecb.europa.eu/mopo/implement/omo/html/communication-history.fr.html) : annonce d'opération 18 mars à 09:15 CET, soit 08:15 UTC. Un [article de recherche de la BCE](https://www.ecb.europa.eu/pub/pdf/scpwps/ecb.wp2668~3f5a65348b.en.pdf#page=17) confirme a posteriori 75,82 Md$ à 84 jours ; cette vérification ne date pas la diffusion du résultat. Le document [du groupe de contact de la BCE](https://www.ecb.europa.eu/paym/groups/pdf/mmcg/20200324/Item_2ii_ECB_operations_Barclays_Unicredit.pdf#page=1) donne les deux montants arrondis, non une horloge contemporaine.

[Requête officielle bornée](https://markets.newyorkfed.org/api/fxs/usdollar/search.json?startDate=2020-03-16&endDate=2020-03-20&dateType=trade) : 2 561 octets ; [schéma API](https://markets.newyorkfed.org/static/docs/markets-api.yml) : 143 746 octets et définition du filtre par date d'opération. Vérifications : 8/8 maturités concordent avec les écarts en jours après règlement ; aucune contrepartie privée ni observation de marché. Deux sorties identiques de `python research/token_grammar/swaptenor_d1_709.py response.json` ; SHA code `22f08c8116f0d38841f23643a0625c70927e51e723c26002529949baee3d84b1`. Sorties uniquement agrégées. Pas de BTC, de score ni de réserve. Une suite utile requerrait une séquence de résultats locaux datés ou un délai prudent démontré, pas seulement la date du swap.

[Protocole](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Script](../../../research/token_grammar/swaptenor_d1_709.py).
