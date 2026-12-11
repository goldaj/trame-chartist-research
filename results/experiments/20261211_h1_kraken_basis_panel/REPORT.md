# Kraken : 4 255 heures contiguës, prêtes pour un pilote court

Le panneau PI_XBTUSD de base future–spot couvre **4 255 compartiments horaires consécutifs**, du 7 juillet 2021 16 h UTC au 31 décembre 2021 23 h UTC (borne exclue). Vérification : aucun trou, 10 lignes de jointure identiques sur les chevauchements, aucune ligne 2022. Quatre requêtes avaient échoué dans le premier envoi parallèle ; le rejeu limité à deux flux a récupéré les fenêtres. La réponse de borne finale est exclue.

[Méthode d’horloge](../20261211_d1_kraken_basis_clock/REPORT.md) : le timestamp de début n'est pas la disponibilité de la valeur. Futur pilote prévu : une garde horaire additionnelle, variante décalée, témoin de niveau simple, découpage chronologique avec embargo, pré-enregistrement avant fit, aucune extrapolation au-delà de 2021. Pas de score calculé sur ce cycle.

Rejeu : `python ../20261211_h1_kraken_basis_bracket/check.py july` ; `python complete.py aug-dec` ; `python verify.py july aug-dec`. SHA-256 des fichiers d’août à décembre sont sortis par les scripts ; exemple décembre `eed797a59f63c4959b8e29db637f57b2b6663baa27e5e3ca66fe4e2486866c75`. [Source Kraken](https://docs.kraken.com/api-reference/analytics/market-analytics). Aucun prix, aucun label ni aucune donnée par cas redistribués.
