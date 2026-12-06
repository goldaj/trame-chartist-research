# D1-69 · CHIRAL

**L’ordre signé des paires n’améliore pas TWIN** sur les 1 826 clôtures : **54,23 % contre 54,52 %**, −0,29 point (IC apparié mensuel 95 % [−0,68 ; +0,05]). Le Brier s’améliore légèrement en valeur brute, sans incertitude comparative estimée pour cet écart. Tests de direction et d’ordre confirmés sur fixture, pas de signal directionnel démontré.

| Version | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN seul | 54,52 % | 0,247736 |
| TWIN + paires CHIRAL | 54,23 % | 0,247727 |
| Paires après permutation causale fixe | 53,98 % | 0,247766 |
| Contraste des deux moitiés de fenêtre | 53,97 % | 0,247794 |

**Ce que le token mesure réellement.** Pour deux retours de même signe, le poids proposé se réduit exactement à `(b−a)/(|a|+|b|)`, une pente relative. Pour des signes opposés, il vaut le signe du retour tardif multiplié par l’écart absolu relatif de leurs amplitudes. L’identité globale avec une pente a été rejetée par une première fixture avant toute lecture de la cohorte ; les deux identités par classe ont ensuite été vérifiées sur toutes les paires. C'est une description compacte et interprétable, pas une nouvelle loi de marché. CHIRAL bat descriptivement ses témoins à quatre champs, mais aucune borne corrigée ne passe.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_69_CHIRAL.md) · [Code](../../../research/s3r_d1/chiral.py) · [Mesures](metrics.json). Référence TWIN reproduite exactement, causale et invariante en unité ; deux exécutions identiques octet à octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.chiral --out daily69`. Pas d'ouverture des réserves.
