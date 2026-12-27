# Âge depuis le halving et transition BTC — J+1

**Verdict : pas de gain, support de la phase précoce insuffisant.** Sur 731 jours MONITOR, PHASE 55,133 % contre LAST 57,362 %, borne descriptive −5,338 points. L'âge seul 53,353 %. Le témoin de date retardée 50,783 % et celui du cycle civil 52,725 %. Le 0–180 jours après événement n'a qu'une observation TRAIN, contre 181 MONITOR ; le repli LAST a lieu précisément sur ces 181 dates. Ce protocole ne constitue donc pas une validation du régime post-halving. L'exclusion commune pour le témoin retardé a fortement réduit ce support ; ne pas corriger le protocole en fonction des résultats. Une autre campagne aurait besoin de cycles antérieurs dont la source et disponibilité sont qualifiées, et d'une séparation appropriée.

| Règle | BA | Delta LAST (pp) | Borne inf. (pp) | Réparations / dégradations | Replis |
|---|---:|---:|---:|---:|---:|
| LAST | 57.362 % | 0.000 | 0.000 | 0 / 0 | 0 |
| PHASE | 55.133 % | -2.228 | -5.338 | 97 / 96 | 181 |
| AGE | 53.353 % | -4.008 | -7.368 | 132 / 152 | 181 |
| LAG30 | 51.429 % | -5.933 | -11.182 | 216 / 248 | 77 |
| PLACEBO | 50.783 % | -6.579 | -10.416 | 94 / 145 | 0 |
| CAL | 52.725 % | -4.637 | -7.269 | 85 / 102 | 366 |

### Provenance et limites

Deux événements déjà documentés : [2016](../20261208_s3r_exotic_blockmedian/REPORT.md) et [2020](../20261208_s3r_d1_halvingwindow/REPORT.md), archives Esplora avec liens entre blocs contrôlés. Le jour d'événement +7 jours est une hypothèse conservatrice de disponibilité, pas une horloge de réception démontrée. La tentative de lecture documentaire de 210000 n'a renvoyé aucune donnée ; exclu, pas de réessai répétitif. Les dates ne permettent pas d'anticiper un futur événement. Un seul cycle TRAIN admissible, une seule nouvelle occurrence MONITOR ; macro confondue avec évolution du marché, aucune identification causale. 

Protocole avant ajustement 37a7d75a2e15e9d1100cb7c56223404ab56ec2cf. TRAIN 1084, MONITOR 731, 6 bras, deux exécutions identiques V8 1,10 s. FNV source, grille et fixture d'embargo PASS. Reproduction : node runner.js <CSV limité aux lignes 1–3654 LF final>. TWIN 56,317 % historique non apparié. Aucun objectif 60 % confirmé, réserve 2022–26 fermée. Pas de conseil financier.
