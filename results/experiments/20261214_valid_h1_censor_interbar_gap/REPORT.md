# VALID · Les sauts entre bougies ne transfèrent pas l’avantage CENSOR

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

10 365 désaccords d’ajustement, puis 3 349 et 3 063 en test dans les grilles annuelles complètes de 8 760 origines. Référence CUT 56,830 % et 53,807 %. À chaque origine, heure M1 terminée au moins une heure auparavant ; la somme saut + corps reproduit le mouvement entre clôtures consécutives, ce qui ne permet pas de déduire le spread.

| Routeur | BA 2020 | BA 2021 | Corrigées / ajoutées 2020 puis 2021 |
|---|---:|---:|---:|
| Contexte | 56.830 % | 53.807 % | 0/0 puis 0/0 |
| Ajout des sauts | 56.884 % | 53.807 % | 7/2 puis 0/0 |
| Mouvement intraminute | 56.830 % | 53.807 % | 0/0 puis 0/0 |
| Sauts retardés de sept jours | 56.807 % | 53.807 % | 0/2 puis 0/0 |

Le léger gain ponctuel du saut en 2020 (+0,054 point) repose sur neuf décisions, borne basse −0,013 point ; 5,15 % des témoins à nombre de bascules égal font au moins aussi bien. En 2021, zéro bascule malgré 3 063 occasions. Le classement d’erreurs est pratiquement identique au contexte seul (AUROC 0,514 puis 0,509). L’oracle individuel, qui connaît les résultats, reste à 74,037 % et 70,655 %. Aucun seuil de suivi adopté.

Verdict : distinguer structure du mouvement et qualité du classement des erreurs. Pas d’avantage transférable sur ce lot, aucun prix ou décision unitaire à publier, réserve fermée. Même commande que l’essai d’amplitude horaire, avec les deux gels et le dossier de minutes.
