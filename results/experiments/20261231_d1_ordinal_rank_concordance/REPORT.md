# J+1 · Concordance ordinale de trajectoire

**Conclusion : le rang orienté de la clôture contre ses extrêmes n'apporte pas de gain robuste.** Sur 2020–21, CONCORD 53,715 % contre LAST 57,362 %, COUNT8 52,992 % et rotation 52,241 %. 129 réparations et 135 dommages face à LAST, dont 10R/128D dans la classe non-hausse, 119R/7D dans la classe hausse : redistribution fortement asymétrique des erreurs. Bornes inférieures appariées −6,669 points face à LAST, −2,048 contre COUNT8, −0,462 face à sa rotation ; plafond conditionnel 57,362 % sur 692/731 origines soutenues. DISSENT 48,702 % contre rotation 51,957 %, TAIL 52,863 %. TAIL et sa rotation sont identiques par construction, donc un seul témoin effectif.

| DEV | Jours | LAST | COUNT8 | CONCORD | ROT | DISSENT | ROT | TAIL | ROT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44.059 | 55.274 | 49.623 | 46.549 | 45.422 | 55.046 | 51.103 | 51.103 |
| 2016 | 366 | 46.932 | 54.954 | 49.734 | 47.353 | 48.526 | 47.005 | 46.062 | 46.062 |
| 2017 | 365 | 53.403 | 49.180 | 51.454 | 47.632 | 49.821 | 51.037 | 50.458 | 50.458 |
| 2018 | 365 | 55.632 | 51.347 | 54.160 | 52.257 | 51.036 | 53.091 | 52.236 | 52.236 |
| 2019 | 365 | 48.995 | 50.239 | 50.473 | 50.657 | 46.732 | 46.005 | 50.158 | 50.158 |
| 2020–21 | 731 | 57.362 | 52.992 | 53.715 | 52.241 | 48.702 | 51.957 | 52.863 | 52.863 |

CONCORD bat sa rotation en borne inférieure sur 2015 (+0,600 point) et 2017 (+0,093) uniquement ; il reste inférieur à COUNT8 en 2015 et LAST en 2017. 4/36 bornes positives LAST, toutes 2015 dont un doublon TAIL-ROT ; 0/36 COUNT8 et donc 0 conjointes. Maximum BA 55,046 % (DISSENT-ROT 2015), maximum plafond double support 58,650 % (même placebo). Aucun 60 %. Le changement temporel conjoint de sept barres est un contrôle partiel, pas une preuve d'indépendance. On ne retouche pas ces seuils.

## Reproductibilité

[Protocole avant fit](PROTOCOL.md), commit `547b2cdbade946937f2c762be9b87681a74dac20`. [Code](check.js) · [agrégats](metrics.json). 12/12 scores LAST/COUNT8 exactement reproduits, 1 225 géométries, 6 561 mots synthétiques (3 370/2 752/0 codes distingués par rotation), 116 préfixes, deux exécutions identiques 2,609 et 2,578 s, FNV `72f432f05d89cb7d`. Source Bitstamp D1 2012–2021, empreinte vérifiée, ni prix ni décisions individuelles publiés. 48 évaluations/rejeux dont 36 nouvelles configurations/périodes, y compris les témoins et six TAIL-ROT dupliqués ; pas 36 stratégies uniques. Réserve 2022–26 fermée.
