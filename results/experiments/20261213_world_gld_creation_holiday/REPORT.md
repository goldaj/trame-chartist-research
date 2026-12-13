# WORLD — la commande de paniers GLD ferme plus tôt à Thanksgiving

Suite ciblée aux [trois horloges GLD](../20261213_world_gld_creation_clock/REPORT.md). Le [10-K GLD 2021, « Creation and Redemption of Shares »](https://www.sec.gov/Archives/edgar/data/1222333/000119312521340496/d121499d10k.htm) fixe la limite de réception des ordres de création et de rachat à **16 h New York ou à la fin de la séance régulière NYSE Arca si elle est antérieure**. Le [calendrier publié par ICE dès 2019](https://ir.theice.com/press/news-details/2019/NYSE-Group-Announces-2020-2021-and-2022-Holiday-and-Early-Closings-Calendar/default.aspx) annonce fermeture du 25 novembre 2021 et clôture anticipée le vendredi 26.

| Date new-yorkaise | Limite de commande de paniers selon la règle | Effet d’une clôture standard codée par erreur |
|---|---|---|
| 24 novembre 2021 | 16 h = **21 h UTC** selon horaire régulier | aucun écart |
| 25 novembre | pas de séance régulière | faux événement |
| 26 novembre, séance écourtée | 13 h = **18 h UTC** | fenêtre fictive de **3 heures** |

Une limite commerciale connue d'avance ne donne ni l'heure de réception d'un ordre précis, ni l'heure de livraison des lingots, ni la première mise en ligne du nombre de parts. La comparaison indique comment corriger un témoin de calendrier : **ne jamais remplacer un jour fermé par un zéro de flux**. Les essais bornés de récupération de l'acceptation EDGAR (API de soumissions et dépôt complet/index) n'ont renvoyé aucun octet ; aucun nouveau timestamp d'acceptation n'est donc attesté. Aucun score, aucune réserve.