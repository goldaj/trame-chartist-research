# D1-930 — retour centré et repli d'impossibilité

Sur les **1 826** dates communes, précision équilibrée **52,885 %** en entraînement long et **52,783 %** en court, contre **54,521 %** pour TWIN. Écart long **−1,635 point**, IC mensuel à 95 % **[−2,928 ; −0,324]**. 234 clôtures heureuses et une branche de repli sur impossibilité réelle. La correction est appliquée aux fenêtres complètes, pas réservée aux clôtures : les 155 changements de décision en long ne montrent donc pas que le masque seul était en cause.

Témoins longs : retour ordinaire **53,605 %**, état à la huitième lettre **53,538 %**, durée sans statut **53,724 %**, seules marges **54,054 %**. Dans le court, la grammaire devance légèrement les témoins ordinaire et fixe, mais reste en dessous de la durée et des marges. La nouvelle frontière et l'état de repli ne sont pas promus.

[Protocole avant fit](https://github.com/goldaj/trame-chartist-research/commit/feab97011a1587c05edc110f3397e6775b346f45) ; précontrôle UTC sur trois dates et double rejeu à l'identique. Commande : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/centered_d1_930.py /tmp/trame-d930`. Aucune réserve ni publication par cas.
