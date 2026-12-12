# H+1 : l’ordre des désaccords BTC–ZEC n’améliore pas CUT

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Parseur](../20261212_gram_handoff_zec_coverage/REPORT.md). Les **4 401 heures appariées** du second semestre 2021 sont conservées. Correction possible uniquement à 100 émissions, modèle ajusté sur 117 émissions antérieures. Le modèle a même repli CUT hors signal ; le témoin garde la durée, le signe terminal et les comptes A/B.

| Bras | Précision équilibrée | Corrigées / ajoutées |
|---|---:|---:|
| CUT | 54,955 % | 0 / 0 |
| Correction simple aux émissions | 55,047 % | 13 / 9 |
| Contenu sans ordre | 54,979 % | 12 / 11 |
| Contenu et ordre | 54,933 % | 12 / 13 |

Écart de l'ordre vs CUT −0,022 point, IC mensuel [−0,313 ; +0,275]. Même un oracle corrigeant à coup sûr les 41 erreurs présentes aux émissions plafonne à **55,884 %** sur ce lot. Ce plafond ne concerne pas les variantes utilisant aussi des fragments ouverts. Aucune variante retenue. Un même Ridge avec constantes apprises, retrait 0,1 et poids 0,5 est utilisé pour les trois bras ajustés. Clôtures UTC vérifiées ; retour des étiquettes de suivi sans effet sur fit. Ni réserve ni ordre.

Depuis le checkout TRAME : `PYTHONPATH=. python results/experiments/20261212_h1_zec_handoff_pilot/check.py results/experiments/20261212_gram_handoff_zec_coverage/check.py DOSSIER MANIFESTE`. Données de marché de [Binance Public Data](https://github.com/binance/binance-public-data), statistiques agrégées pour recherche non commerciale, [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Spot Binance et non marché natif Hyperliquid ; aucun prix ni choix par origine redistribué.
