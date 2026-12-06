# Cycle 68 · SCALE : donner la même échelle aux nouveaux champs

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/b858dce16cf0d7141182ff617c1a67217952004b/research/s3r_exotic/PROTOCOL_68_SCALE.md). Avec la Ridge d'origine, deux champs équivalents à une unité près ne reçoivent pas la même pénalisation effective si leurs amplitudes sont petites. On calibre uniquement les paquets nouveaux sur TRAIN; les masques, le socle, le budget et la règle de prédiction restent inchangés.

| Paquet | Original | Rééquilibré | Témoin mécanique rééquilibré | Bruit même largeur |
|---|---:|---:|---:|---:|
| WAKE, 1 champ | 55,714 % | 55,687 % | 55,721 % | 55,606 % |
| CANCEL, 10 champs | 55,721 % | 55,607 % | 55,585 % | 55,680 % |
| CAIRN, 8 champs | 55,680 % | 55,704 % | 55,647 % | 55,582 % |

CUT reste à 55,714 %. La remise à l'échelle ne fait passer **aucune des trois familles** au-delà du critère préspecifié. L'aire WAKE est multipliée par 30 à 34 selon le pli, sans gain de direction. CAIRN rééquilibré améliore le Brier ponctuel (0,245461 contre 0,245478 original et 0,245642 pour CUT) mais son écart de précision directionnelle à CUT est −0,010 point, IC apparié −0,229 à +0,197. Ce test n'établit pas le gain en Brier.

La fixture valide le mécanisme d'échelle : 51 % à l'amplitude d'origine, 100 % après rééquilibrage d'un signal artificiel parfait. Cela ne prédit rien pour BTC. Les 15 scores originaux (trois variantes × cinq années) concordent avec les archives locales. Facteurs indépendants des altérations du test; deux exécutions identiques octet pour octet. BTC/USD Bitstamp, 43 800 origines, cinq plis annuels 2017–21, aucune réserve ouverte. Python 3.12.16 / NumPy 2.3.5. [IC, Brier, facteurs et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.scale --out exotic68`

**Suite possible :** changer la structure du token. Plutôt que des distances numériques additionnées, combiner quelques lettres interprétables (rang récent, sens du dernier choc, position dans le profil historique) dans une grammaire factorisée. Comparer les votes séparés, un couplage de paires et un témoin qui laisse les mêmes marges mais retire l'association des lettres à l'intérieur du token. Fixer la capacité et le lissage par TRAIN.
