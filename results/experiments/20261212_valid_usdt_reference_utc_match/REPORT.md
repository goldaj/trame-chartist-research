# VALID — Le fixing s'aligne mieux avec Bitstamp, sans être interchangeable

[Protocole](PROTOCOL.md) 2f5394a. Rejouer `python check.py` depuis la racine des téléchargements ; [CSV logique Coin Metrics](../20261212_world_usdtusd_community_reference/REPORT.md) et [réponse Bitstamp](../20261212_world_usdtusd_daily_coverage/REPORT.md) vérifiés aux SHA. 199 clôtures communes aux trois variantes, 197 paires adjacentes continues. Fixer la convention sur le fournisseur, non sur la meilleure métrique.

| Horloge de la référence USDt | Écart médian à la clôture Bitstamp | Accords de signe |
|---|---:|---:|
| Fixation au lendemain | 1,665 pb | 128/197 (65,0 %) |
| Date étiquetée prise pour la fixation | 2,439 pb | 102/197 (51,8 %) |
| Fixation retardée d'un jour | 2,198 pb | 97/197 (49,2 %) |

Le taux agrégé avec sa vraie date de fixation est plus proche, mais environ un tiers des signes ne concordent toujours pas. Un marché et une référence agrégée n'ont pas les mêmes pondérations, observations ou délais d’arrivée des données ; ce test ne certifie pas l'heure historique de diffusion. La comparaison des deux décalages est descriptive, sans lecture des prix BTC, gain prédictif ou réserve.
