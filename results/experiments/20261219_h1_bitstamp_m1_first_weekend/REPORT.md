# Extension minute du week-end : première requête sans réponse

Le [protocole](PROTOCOL.md) visait les 6 et 7 octobre 2018. La première demi-journée du 6 octobre n'a produit aucun fichier : délai de connexion dépassé à 12 s (curl 28). Arrêt du lot sans faire les trois autres requêtes. Reproduction exacte de la première tentative :

```sh
s=$(date -u -d '2018-10-06' +%s)
curl -fsS --max-time 12 --max-filesize 524288 "https://www.bitstamp.net/api/v2/ohlc/btcusd/?step=60&limit=720&start=$s&end=$((s+43140))"
```

La fenêtre qualifiée reste **7 200 minutes / 120 heures (1–5 octobre)**. Le délai ne prouve ni l'absence de données ni une divergence d'étiquettes. Aucune substitution ou interpolation, aucune prévision, réserve fermée. Ne pas répéter en boucle cette acquisition ; rechercher une extension par lots plutôt que par reprise immédiate.
