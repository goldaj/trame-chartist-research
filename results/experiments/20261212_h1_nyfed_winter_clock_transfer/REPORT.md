# Prêt de titres SOMA : transfert d'horloge en novembre 2021

[Protocole](PROTOCOL.md) · [Code](check.py) · `python check.py <cache-privé>`. Deux requêtes à la [Markets API](https://markets.newyorkfed.org/static/docs/markets-api.html), sans cible BTC.

| Fenêtre | Enchères admissibles | Origines à la garde locale | Intersection avec 18 h UTC fixe | Avant la garde locale dans le témoin fixe |
|---|---:|---:|---:|---:|
| 1–5 novembre | 5 | 40 | 40 | 0 |
| 8–12 novembre | 4 | 32 | 28 | 4 |

Le 11 novembre n'a aucun résultat dans la réponse. Les neuf enchères présentes indiquent 12 h 16 ET pour lastUpdated. La garde 14 h ET passe de 18 h à 19 h UTC ; le contrôle à 15 h ET recouvre 63 des 72 origines de la garde principale. « Avant la garde » ne prouve pas une fuite avant publication : l'heure exacte de réception n'est pas attestée. Garder l'heure locale et le masque d'absence.

**Autre incompatibilité observée :** le 10 et le 12 novembre, la totalité du nominal non servi (respectivement 0,0127 % et 0,4762 % du nominal demandé) vient de titres non servis du tout. Leur taux n'est pas observable : conclure « les titres rationnés ne sont pas ceux des taux élevés » serait excessif. Un futur token devrait séparer « taux haut et rationnement », « ailleurs, taux connu » et « attribution inconnue », et conserver le ratio global distinct.

SHA-256 : 1–5 novembre `9ebf21358181cb2503ed55fc2a7b5d4c0c8c00d924be9cc64c91e6674f31f890` ; 8–12 novembre `1ddf317c4fd1c37e294a5e58986840b574d7b9544e3896c3b795a6f594b17146`. Aucun prix ou titre individuel reproduit, ni score, ni ouverture de la réserve.
