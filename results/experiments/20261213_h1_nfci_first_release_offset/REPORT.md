# H+1 — Le niveau et la variation du NFCI d’époque dégradent ce test

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)

| Bras gelé après TRAIN 2017–18 | BA, mêmes 26 280 heures 2019–21 | Brier | Réparées / dégradées vs CUT |
|---|---:|---:|---:|
| CUT | **55,966 %** | **0,245201** | — |
| Âge et phase hebdomadaire | 55,891 % | 0,245229 | 362 / 367 |
| Âge, niveau et variation NFCI | 55,209 % | 0,245779 | 935 / 1 172 |

Le contenu ajoute **−0,682 point** contre l’âge seul (IC descriptif apparié par blocs **[−1,051 ; −0,334]**), et −0,757 point contre CUT. Plus de décisions changent, sans amélioration ; Brier se dégrade également. Cohorte de référence locale, pas le score global CUT. Le [pilote quotidien](../20261213_d1_nfci_first_release_offset/REPORT.md) ne valide pas non plus ces champs : ce sont des horizons différents sur des années et éditions communes, pas des réplications indépendantes. Ne pas promouvoir le niveau brut ni la variation dans ce décodeur ; maintenir les archives qualifiées pour une hypothèse distincte préspécifiée, plutôt que régler après coup l’amplitude.

MONITOR 25 680 heures actives / 26 280, **157 dates d’édition** et 24 heures absentes de la grille du gel. Blocs de 672 heures observées, qui ne sont pas toujours exactement 28 jours à cause du trou. TRAIN 16 727/17 520 heures actives (102 dates). Repli exact sur les probabilités CUT sinon. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py ARCHIVE_LOCALE_CUT EXPORT_ALFRED` ; deux relectures concordantes, contrôles d’empreinte et de causalité, aucune donnée ou prévision individuelle publiée et aucune réserve utilisée.
