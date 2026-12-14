# ZEC comme cible · Quatre corrections à J+1, premier résultat exploratoire

[Protocole](PROTOCOL.md) · [Code](check.py) · [Récupération](pull.sh) · [Empreintes](sources.json) · [Métriques](metrics.json)

Direction de **ZEC/USDT au comptant sur Binance**, pas BTC, pas le perpétuel Hyperliquid, pas le prix USD du ZEC. Douze archives officielles 2021 épinglées, 8 743 heures valides et 358 jours complets ; quatre lignes non conformes écartées. Les fenêtres des dix dernières clôtures sont contiguës et les trous se répercutent sur l’admissibilité. Aucun remplacement par un prix de week-end ou une interpolation.

| Horizon, dates du S2 2021 | TRAIN / test | Référence rendements | Retour strict par saut | Corrections / nouvelles erreurs | Quantile bas du delta |
|---|---:|---:|---:|---:|---:|
| H+1 | 4 279 / 4 374 | 52,064 % | 51,904 % | 63 / 70 | −0,460 pt |
| J+1 UTC | 128 / 152 | 52,087 % | **54,618 %** | **4 / 0** | +1,282 pt |

Le témoin retour simple à J+1 fait 52,689 % (1/0) et la persistance 52,226 %. Sur le strict J+1, 54 émissions, seules 4 changent la direction, et le Brier baisse de 0,248800 à 0,248333. La borne appariée de ce petit lot est exploratoire : quatre corrections ne suffisent pas à établir un avantage stable. Il faut reproduire sur un millésime différent à paramètres gelés, sans sélectionner la paire ou l’année après coup. À H+1 le retour simple fait 52,488 % avec borne négative ; aucun gain établi.

Rejeu : `bash pull.sh DOSSIER` puis `python check.py DOSSIER sources.json`. [Provenance Binance](https://github.com/binance/binance-public-data), statistiques agrégées pour recherche non commerciale selon [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Aucun cours ni prévision unitaire publiée, pas d’ordre ni réserve.