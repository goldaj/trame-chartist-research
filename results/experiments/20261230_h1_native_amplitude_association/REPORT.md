# Transport H1 natif du contraste direction/amplitude

**Résultat négatif sans ambiguïté.** Les 16 nouveaux scores sont des alias exacts de LAST ajusté (0 décision différente dans les deux fenêtres), malgré des codes et cellules distincts. Aucune borne positive contre LAST ou COUNT8, aucune BA ≥60 %. Les 4 BA de référence sont reproduites.

## Protocole et vérification

[Préenregistrement](PREREGISTRATION.md). Même 16 SHA, BTC/USD Bitstamp, TRAIN 4 215, CAL 4 416, deux fenêtres de 1 335 fermetures H1, sans traverser les lacunes du calendrier. Les catégories d'expansion et contraction sont calculées sur huit rendements ppm signés clos : ACCEL compare les effectifs, UP-DIR/DOWN-DIR le signe de la somme des signes dans leurs groupes, ASSOC la différence des moyennes des signes par produits croisés. Absence de groupe séparée, égalités d'amplitude exclues. JOINT = ACCEL×ASSOC. ROT/REV déforment uniquement les amplitudes, LAG7 utilise les amplitudes de sept heures antérieures. Le dernier signe brut ancre les codes ; LAST, la décision de repli, est ajustée sur TRAIN. Le score réel exige un support de 5 par classe dans TRAIN (pas CAL) ; le plafond restreint utilise TRAIN ET CAL et est rétrospectif. Bootstrap apparié 1 000 blocs de 24 h, quantile inférieur unilatéral 5 %, sans correction de multiplicité.

78 125 mots exhaustifs (sept symboles, alphabet −2 à 2), 364 préfixes, invariances de mise à l'échelle et inversion des signes, contrôle indépendant par listes. Deux exécutions exactes 3,852 et 3,355 s, SHA-256 du résultat natif 8e5a100c6d066ab102b4724c921ea16ed74417f5fad1815eed110cb4a5cbd6ef. [Code](run.py) et [agrégats](results.json) (JSON réencodé, donc SHA différent du fichier natif). Réserve 2022–2026 fermée.

## Diagnostic

- ASSOC couvre 1326/1335 puis 1330/1335 en TRAIN et CAL. JOINT diffère du code ASSOC sur 974 puis 1008 dates (les alphabets sont de tailles différentes), mêmes supports, zéro bascule. Toutes les décisions sont LAST : 54,954 puis 57,019 %.
- DOWN-DIR 2019 août–septembre : 1177 codes différents d'ASSOC et support intégral. Plafond 56,337 % contre LAST 54,954 %, mais aucune décision activée. La seconde fenêtre n'a même pas ce surplus de capacité.
- Dans la seconde fenêtre, tous les plafonds libres et soutenus coïncident (à l'arrondi) avec LAST 57,019 % ; aucun ajustement sur les mêmes cellules ne permettrait d'atteindre 60 %, même avec les réponses. Témoins temporels eux aussi alias.

Cette représentation ne fournit pas de gain sur les fenêtres testées ; sa complexité supplémentaire n'est pas activée. Ne pas retoucher les seuils à partir de ces observations. 

| Fenêtre | Code | BA % | b LAST pt | b COUNT8 pt | TRAIN / dual | Diff code ASSOC | R/D | Libre % | Dual % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | LAST | 54,954 | — | — | —/— | — | — | — | — |
| 2019AugSep | COUNT8 | 55,268 | — | — | —/— | — | — | — | — |
| 2019AugSep | ACCEL | 54,954 | 0,000 | -0,632 | 1335/1335 | 687 | 0/0 | 54,954 | 54,954 |
| 2019AugSep | UP-DIR | 54,954 | 0,000 | -0,632 | 1333/1333 | 458 | 0/0 | 55,111 | 54,954 |
| 2019AugSep | DOWN-DIR | 54,954 | 0,000 | -0,632 | 1335/1335 | 1177 | 0/0 | 56,337 | 56,337 |
| 2019AugSep | ASSOC | 54,954 | 0,000 | -0,632 | 1326/1326 | 0 | 0/0 | 55,111 | 54,954 |
| 2019AugSep | JOINT | 54,954 | 0,000 | -0,632 | 1326/1326 | 974 | 0/0 | 55,111 | 54,954 |
| 2019AugSep | ASSOC-ROT | 54,954 | 0,000 | -0,632 | 1326/1326 | 850 | 0/0 | 54,954 | 54,954 |
| 2019AugSep | ASSOC-REV | 54,954 | 0,000 | -0,632 | 1325/1325 | 823 | 0/0 | 55,111 | 54,954 |
| 2019AugSep | ASSOC-LAG7 | 54,954 | 0,000 | -0,632 | 1325/1325 | 594 | 0/0 | 54,954 | 54,954 |
| 2019NovDec | LAST | 57,019 | — | — | —/— | — | — | — | — |
| 2019NovDec | COUNT8 | 57,022 | — | — | —/— | — | — | — | — |
| 2019NovDec | ACCEL | 57,019 | 0,000 | -0,157 | 1335/1335 | 738 | 0/0 | 57,019 | 57,019 |
| 2019NovDec | UP-DIR | 57,019 | 0,000 | -0,157 | 1335/1335 | 433 | 0/0 | 57,019 | 57,019 |
| 2019NovDec | DOWN-DIR | 57,019 | 0,000 | -0,157 | 1335/1335 | 1180 | 0/0 | 57,019 | 57,019 |
| 2019NovDec | ASSOC | 57,019 | 0,000 | -0,157 | 1330/1330 | 0 | 0/0 | 57,019 | 57,019 |
| 2019NovDec | JOINT | 57,019 | 0,000 | -0,157 | 1330/1330 | 1008 | 0/0 | 57,019 | 57,019 |
| 2019NovDec | ASSOC-ROT | 57,019 | 0,000 | -0,157 | 1329/1329 | 852 | 0/0 | 57,019 | 57,019 |
| 2019NovDec | ASSOC-REV | 57,019 | 0,000 | -0,157 | 1329/1329 | 797 | 0/0 | 57,019 | 57,019 |
| 2019NovDec | ASSOC-LAG7 | 57,019 | 0,000 | -0,157 | 1331/1331 | 679 | 0/0 | 57,019 | 57,019 |
