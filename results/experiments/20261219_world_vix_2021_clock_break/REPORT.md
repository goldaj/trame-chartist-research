# VIX spot : dernier tick, fichier quotidien et règlement ne sont pas interchangeables
[Protocole](PROTOCOL.md). À compter du **27 septembre 2021**, le canal spot principal CSMI prolonge sa diffusion de **16:15:00 à 16:15:15 ET**. La fenêtre « jusqu'à 16:16 ET » de certains fichiers DataShop désigne les champs inclus, pas la dernière valeur spot ni l’heure de livraison. [Annonce Cboe](https://datashop.cboe.com/new-product-launch-high-level-option-sentiment-10222021).

| Exemple de séance régulière | Heure de fin nominale du canal (UTC) | Première origine H+1 strictement ultérieure |
|---|---|---|
| Vendredi 24 septembre 2021 (ancienne règle) | 20:15:00 | 21 h |
| Lundi 27 septembre 2021 (nouvelle règle) | 20:15:15 | 21 h |
| Mardi 9 novembre 2021 (heure d'hiver) | 21:15:15 | 22 h |

Conversions reproductibles en ISO avec offsets −04:00 puis −05:00 ; pas de reçu historique établi et pas d'extrapolation aux demi-séances. La clôture SPX ne rend pas disponible le dernier VIX du même jour pour une entrée jointe : il faut vérifier le reçu du champ VIX et le produit. La [FAQ DataShop](https://datashop.cboe.com/faqs) distingue une livraison SFTP des fichiers quotidiens d'actions/options le lendemain (horaire typique, pas garantie) ; cela ne fixe pas le reçu des fichiers publics VIX. Le [règlement final des futures](https://www.cboe.com/tradable_products/vix/faqs) se fait via une cotation spéciale d'ouverture ; le règlement quotidien est encore une autre série. Aucune valeur de marché téléchargée, aucun score ou réserve ouverte.