# D1-1159 · Alias ordinal de moments

[Transfert de H1-1260](../20261211_s3r_exotic_alias_moments_histogram/REPORT.md), [protocole préalable](PROTOCOL.md), deux relectures aux mesures identiques et précontrôle UTC sur trois dates. 150 fermetures sur 1 826 jours, dont 81 blocs gloutons disjoints. Variante stricte : 3 occurrences MONITOR, aucune TRAIN ; pas d’ajustement global strict. L'arm strict restreint au masque élargi est identique à l'histogramme puisqu'aucun champ strict n'est appris.

Précision équilibrée **54,105 %** contre TWIN **54,521 %**, −0,415 pp, IC apparié mensuel exploratoire [−1,572 ; +0,783] pp. Brier 0,247662 contre 0,247736. Durée seule et durée+carrés sans cube : 54,207 %. Sur les seules origines éligibles au routage, la correction cubique donne 53,953 % sur la cohorte complète, l’histogramme 54,063 %. Aucun avantage retenu, aucune réserve ouverte.

[Code](../../../research/token_grammar/alias_moments_histogram_d1_1159.py) · [Mesures](metrics.json).