# Audit de l'extinction des corrections hors actif

[Préenregistrement](DIAGNOSTIC_PROTOCOL.md) `cc1044d72dada55325b00946eb01c48baabf6d93` · [Code](diagnostic.py) · [Agrégats](diagnostic.json). 168/168 BA du parent reproduites exactement, 16 SHA, 256 fixtures, 188 préfixes, deux reprises 6,425/6,150 s identiques (SHA-256 complet `caf7c5926dba73d1308c52c59e59b6e1bda4d492444bc3663ba0183a31eb1745`). Aucune nouvelle variante évaluée en BA. Distinguer origines-représentations appariées, pas jours indépendants : les actifs et codes se recoupent.

| Code | Corrections natives | Réparations rétrospectives | Support ≥2 | Votes ≥2 | Mêmes pairs ≥2 | Support 3 | Votes 3 | Mêmes pairs 3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| COUNT | 757 | 358 | 393 | 696 | 393 | 393 | 393 | 393 |
| BODY-POS | 638 | 323 | 0 | 409 | 0 | 0 | 122 | 0 |
| VOL-RANK | 832 | 409 | 0 | 598 | 0 | 0 | 277 | 0 |
| SPAN-RANK | 752 | 368 | 0 | 400 | 0 | 0 | 0 | 0 |

**Le support est bien le facteur d'extinction des rangs.** Pour BODY/VOL/SPAN, 2 222 interventions natives, 1 100 réparations et 1 122 dommages ; aucune n'a le support requis dans deux actifs étrangers, alors que 1 407 ont deux votes étrangers contraires à LAST et 399 ont trois. Le seuil 5 par classe n'est donc pas faisable pour les corrections effectivement rencontrées de ces rangs avec ce TRAIN de 148 jours. SPAN n'obtient aucun accord strict à trois même sans gate de support. Le désaccord des fits et le support ne sont pas équivalents. Les comptes d'intersection sont vérifiés à chaque origine.

BTC 2020–21 BODY : 50 corrections natives (31 réparations,19 dommages). Deux votes étrangers : 39 interventions dont 26 réparations,13 dommages ; trois votes : 17 interventions dont 10 réparations,7 dommages, mais aucune ne satisfait le support. Les 11 hors vote2 contiennent 5 réparations et 6 dommages ; le vote n'est pas un oracle. COUNT : support3 et vote3 sélectionnent conjointement 57 interventions (20 réparations/37 dommages) et laissent de côté 22 (16 réparations/6 dommages). Le filtre peut donc retirer préférentiellement des bonnes corrections ; le support seul ne prouve rien sur leur validité.

**Décision :** ne pas retuner le seuil sur MONITOR ni appeler une correction non supportée un signal acquis. Les 2×2 et R/D sont diagnostics rétrospectifs ; aucune variante vote-only ni support-only n'est promue ou évaluée en BA. Sur une nouvelle cohorte préenregistrée, privilégier la qualification d'un support TRAIN plus long ou un code réellement plus parcimonieux, sans ouvrir l'actuelle réserve. Compteurs de simulations inchangés.
