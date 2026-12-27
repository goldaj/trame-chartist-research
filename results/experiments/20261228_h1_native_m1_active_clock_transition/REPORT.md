# Transitions de signes à l'horloge active minute — petit pilote H+1

[Protocole préalable](PROTOCOL.md), `5bd2a1ec93cd1dcafb47afc49b8cb1d68ab69b77`. Sources locales déjà qualifiées, Bitstamp M1 native et cible H1 native, octobre 2018 seulement. 14 fichiers M1 vérifiés, 176 heures exactes avec dernière clôture et volume total identiques à H1. Sept écarts de premier open et un de low ne sont pas corrigés et ces champs ne sont pas employés. Heure frontière exclue faute de H1 précédente ; dernière heure TRAIN exclue car sa cible appartient à la période suivante. Dernière minute écartée des caractéristiques M1. 70 TRAIN (1–3 oct), 48 TEST (4–5 oct), 56 TEST lundis disjoints (8,15,22,29 oct). Aucune nouvelle archive acquise.

| TEST | LAST | CLOCK | ACTIVE | ACTIVE-EO | ACTIVITY | JOINT |
|---|---:|---:|---:|---:|---:|---:|
| 04-05Oct (48) | 61,640 % | 51,587 % | 53,439 % | 55,556 % | 61,640 % | 50,265 % |
| Mondays08-29Oct (56) | 54,194 % | 47,613 % | 51,226 % | 34,194 % | 54,194 % | 52,839 % |

**Pas de gain.** Le mot ACTIVE diffère de CLOCK sur 7 heures dans chacun des deux lots et de son témoin EO sur 29/23 heures. ACTIVE 53,439 % vs LAST 61,640 % puis 51,226 % vs 54,194 %, bornes descriptives −17,832 et −13,871 pp, exactitude brute −2,083 et −7,143 pp. ACTIVITY exact LAST. Le repère LAST >60 % sur 48 heures n'est absolument pas une validation ; la borne est très incertaine et le TEST lundis ne confirme pas le pointage. Le signal actif ne transporte pas un gain, même si la différence d'encodage existe.

Le traitement des minutes sans volume est explicite : horloge civile zéro de transition si une des deux minutes est inactive, horloge active saute les minutes inactives avant de calculer les différences entre clôtures négociées. Il ne faut pas fabriquer des transactions, ni interpréter une minute sans mouvement comme réception/absence de cotation. La fixture confirme un cas où les deux lectures divergent. Le témoin pair-impair conserve les effectifs et change l'ordre, sans présumer une trajectoire réelle.

[Code](run.py), [agrégats](metrics.json), deux sorties identiques SHA-256 `9971b16629f98089ce8d4bffc8ea3ffe64ad1f3236d842ed748a4018772dcbe9`. 6 fits,12 évaluations ; racine des répertoires sources en argument. Les noms de chemins relatifs et empreintes permettent vérification locale, aucune série de marché republiée. CUT gelé non apparié, réserve fermée, aucun ordre, cours brut, poids ajusté, cas individuel. Pas de promotion.
