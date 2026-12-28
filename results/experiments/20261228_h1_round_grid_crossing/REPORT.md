# Grille de prix ronde H+1 : franchissement et excursion
Préenregistrement b96c7fc549f315eea338a7f94ab8ed16bf110521. 16 SHA, 4 368 fixtures exactes, 8 734 TRAIN et deux DEV de 1 438 heures chacun, même support que phase UTC précédent ; LAST reproduit les deux BA antérieures. Les grilles $100 et décalée de $50 donnent 592/527 états de franchissement distincts et 948/970 états joints distincts : non-alias descriptif.

| Fenêtre | Bras | BA % | Borne vs LAST (pp) | Réparations / dommages | NLL | États TRAIN / non vus DEV |
|---|---|---:|---:|---:|---:|---:|
| 2019AugSep | LAST | 55,015 | 0,000 | 0/0 | 0.688567 | 2/0 |
| 2019AugSep | CROSS100 | 55,015 | 0,000 | 0/0 | 0.688366 | 4/0 |
| 2019AugSep | CROSSSHIFT | 55,015 | 0,000 | 0/0 | 0.689548 | 4/0 |
| 2019AugSep | TOUCH100 | 55,015 | 0,000 | 0/0 | 0.689092 | 4/0 |
| 2019AugSep | JOINT100 | 55,020 | -0,137 | 1/1 | 0.688996 | 7/2 |
| 2019AugSep | JOINTSHIFT | 55,015 | 0,000 | 0/0 | 0.689663 | 8/0 |
| 2019AugSep | LAGJOINT100 | 54,876 | -0,346 | 0/2 | 0.690797 | 7/1 |
| 2019AugSep | HALF100 | 55,015 | 0,000 | 0/0 | 0.688082 | 4/0 |
| 2019NovDec | LAST | 56,893 | 0,000 | 0/0 | 0.683715 | 2/0 |
| 2019NovDec | CROSS100 | 56,893 | 0,000 | 0/0 | 0.683341 | 4/0 |
| 2019NovDec | CROSSSHIFT | 56,893 | 0,000 | 0/0 | 0.683411 | 4/0 |
| 2019NovDec | TOUCH100 | 56,893 | 0,000 | 0/0 | 0.682845 | 4/0 |
| 2019NovDec | JOINT100 | 56,893 | -0,139 | 1/1 | 0.682245 | 7/1 |
| 2019NovDec | JOINTSHIFT | 56,893 | 0,000 | 0/0 | 0.682512 | 8/0 |
| 2019NovDec | LAGJOINT100 | 56,753 | -0,291 | 0/2 | 0.685426 | 7/0 |
| 2019NovDec | HALF100 | 56,893 | 0,000 | 0/0 | 0.683710 | 4/0 |

**Conclusion.** Cinq enrichissements reproduisent exactement LAST en décision sur les deux fenêtres (CROSS100, CROSSSHIFT, TOUCH100, JOINTSHIFT, HALF100). JOINT100 change deux directions dans chaque lot, une bonne et une mauvaise ; +0,005 pp puis égalité BA, bornes −0,137/−0,139 pp, idem contre JOINTSHIFT. Le léger gain de NLL de JOINT100 récent (0,682245 contre 0,683715) ne donne aucun gain de classification. Le joint rond a 7/8 états vus en TRAIN et 2 puis 1 non-vus en DEV. LAGJOINT100 dégrade deux cas chaque fenêtre. Aucune preuve d'effet des prix ronds ni d'influence de carnet ; pas de retune de grille. CUT 55,308 % descriptif seulement ; pas de 60 % confirmé. Réserve fermée.

16 évaluations, 2 fenêtres, 8 bras. [Protocole](PROTOCOL.md), [code](run.py), [agrégats](metrics.json). Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py <2018H1/hourly> <2018Q3/hourly> <2018Q4/hourly> <archives2019>`. Aucun prix ou vecteur de prédictions publié.
