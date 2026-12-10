# H1-937 · REPAIRWITNESS-ALIAS

**Le premier conflit réparable se détecte sans essayer tous les retraits.** Au premier échec, les plages antérieures ont toutes un prix commun. Si la plage courante est disjointe d’une plage antérieure, celle-ci doit être retirée. Si une seule est disjointe, les autres plages se recoupent deux à deux et chacune intersecte la courante ; des intervalles réels deux à deux sécants ont un point commun. On retrouve donc exactement le témoin unique, et on calcule une seule largeur restaurée. Un simple contact au bord compte comme intersection.

Rejeu exact des huit champs, avec la convention originale sur les premiers conflits de deux bougies : **100 000** séquences de cinq intervalles sur la grille (28 908 émissions), puis **43 800 origines** H1 de 2017–21 (21 379 émissions), **zéro différence**. Les deux vérifications CPU rendent les mêmes agrégats. Dans deux mesures locales non confirmatoires, le calcul du seul codage passe d’environ 98–104 ms à 86–88 ms ; ce n’est pas une estimation du temps d’un backtest entier.

Aucun nouvel ajustement, score ni changement de grammaire. Code plus simple pour un futur test M1 ; pas de conclusion sur sa direction ni ouverture de la réserve. Le premier essai technique échouait à sérialiser des entiers NumPy ; il a été corrigé puis rejoué.

[Protocole antérieur](../20261210_s3r_exotic_repairwitness/PROTOCOL.md) · [Code](../../../research/token_grammar/repairwitness_audit_h1_937.py) · [Agrégats](metrics.json).
