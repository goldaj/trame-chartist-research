# Grammaire des blocs de désaccord prix-volume (J+1)

[Protocole gelé](PROTOCOL.md) · [Code](run.js) · [Agrégats](results.json) · [Commit de préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/903576f9cfa9360727cd216609ec54bf0427793e)

**Conclusion : aucun gain robuste.** 36 scores nouveaux et 144 replays (180 au total). 65 536 couples binaires synthétiques, distinctions des rotations 35 760 / 46 260 / 47 604 pour MAX/BAL/LATE ; 6 561 contrôles ternaires du parent, 116 préfixes inchangés. Les deux exécutions donnent les mêmes agrégats (19,836 s et 19,208 s, FNV64 du JSON publié 7855655e13924075). 144/144 BA parent identiques. Reserve 2022–26 non ouverte.

| Test | n | LAST | COUNT8 | MAX | MAX-ROT | BAL | BAL-ROT | LATE | LATE-ROT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 55,274 | 45,757 | 43,342 | 51,073 | 47,716 | 42,645 | 45,252 |
| 2016 | 366 | 46,932 | 54,954 | 50,018 | 45,733 | 52,582 | 49,780 | 51,264 | 50,833 |
| 2017 | 365 | 53,403 | 49,180 | 53,187 | 46,169 | 50,131 | 49,178 | 43,987 | 43,970 |
| 2018 | 365 | 55,632 | 51,347 | 46,561 | 50,698 | 47,684 | 54,710 | 49,012 | 53,338 |
| 2019 | 365 | 48,995 | 50,239 | 50,092 | 46,434 | 53,032 | 50,089 | 50,888 | 51,621 |
| 2020–21 | 731 | 57,362 | 52,992 | 53,598 | 50,692 | 49,830 | 51,892 | 53,731 | 48,944 |

BA en %. 2020–21 : MAX 53,598 % contre LAST 57,362 %, 131 réparations et 135 dégradations ; classe0 1R/134D, classe1 130R/1D. Borne appariée −6,406 pts contre LAST et −2,269 contre COUNT8. Les 266 changements masquent une perte forte du rappel de classe0, malgré des totaux R/D proches. 702/731 cas à double appui ; plafond dual 57,362 %. LATE 53,731 % contre rotation 48,944 %, mais borne appariée −0,564 pt ; 116R/141D contre LAST, borne −7,671 pts LAST et −3,663 COUNT. BAL 49,830 % contre rotation 51,892 %. La comparaison au témoin à contenu constant ne valide donc pas un avantage transportable.

Meilleure BA 54,710 % pour BAL-ROT 2018, borne absolue 50,692 %. Plus haut plafond dual 59,054 % pour LATE-ROT 2020–21 (BA réelle 48,944 %). 3/36 bornes positives LAST, 0 COUNT8, 0 les deux, 0 BA ou plafond dual ≥60 %, 0 alias exact LAST. Tous les codes sont conditionnés au signe courant et restent causaux ; une rotation dans la fenêtre ne constitue pas un délai de sept jours. Le contrôle réarrange l'association prix-volume en conservant les deux marges, sans prétendre reproduire parfaitement la structure temporelle. Aucun score d'un modèle CUT/TWIN prétendument reproduit. La famille est non promue : ne pas ajuster les seuils sur cette cohorte, passer à un mécanisme différent.
