# WORLD — pilote Kraken arrêté au plafond d'échecs prévu

Le 3 août 2021, de 12 h à 14 h UTC était la fenêtre fixée. **Une page de 1 000 événements** a été vérifiée. Le premier appel au curseur suivant n'a pas renvoyé de réponse HTTP exploitable ; une seule reprise a été tentée au cycle suivant, avec le même échec. La procédure a donc fermé après **3 tentatives et 1 page admise**, selon la règle des deux échecs de transport. Pas de relance automatique ou modification du curseur.

L'unique préfixe atteint **189,87 secondes de marché** et trois minutes entières non vides. Cela n'établit ni deux heures d'historique, ni une cadence soutenable, ni un défaut du service Kraken en général. Les [deux pages valides d'une autre date](../20261214_world_kraken_dense_page_capacity/REPORT.md) ne peuvent pas combler ce trou. Pas de série prête pour un backtest de direction.

Le chemin via le REST ne suffit pas pour l'instant à justifier une collecte continue. Priorité à une archive par paire et période admissible, ou à une source distincte ; tout nouveau plan de pagination devra avoir un budget et des conditions d'arrêt propres. Les résultats privés de la première page sont conservés sans publication de transactions ligne à ligne. Aucun score, aucune donnée réservée ni frais.

[Protocole](PROTOCOL.md) · [Code](world_kraken_twohour_contiguous.py) · [Bilan agrégé](metrics.json).
