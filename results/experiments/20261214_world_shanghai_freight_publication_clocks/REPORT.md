# WORLD : le fret spot et le fret réglé ne publient pas au même moment

Le **SCFI** mesure les cotations spot au départ de Shanghai, nominalement le vendredi à **07:00 UTC**. Le **SCFIS** s'appuie sur les taux réglés après départ, principalement routes Europe et côte ouest américaine, nominalement le lundi à **07:05 UTC**. Sources : [méthode et heure SCFI](https://en.sse.net.cn/indices/fqaennew.jsp), [méthode et heure SCFIS](https://en.sse.net.cn/indices/intro_scfistt.htm). Une cotation et un règlement d'une autre semaine ne doivent pas être comparés comme s'ils décrivaient le même contrat.

| Comparaison 2021 | SCFI contre tous les vendredis | SCFIS contre tous les lundis |
|---|---:|---:|
| Éditions annoncées dans l’année civile | 52 | 52 |
| Origines horaires UTC où la dernière édition diffère | 79 | 72 |
| Origines à minuit UTC où elle diffère | 4 | 3 |
| Origines horaires où le calendrier naïf donne une édition trop tôt | 0 | **72** |

Sur le [calendrier SCFI d’époque](https://en.sse.net.cn/eninfo/Bulletin/202012/t20201217_1347041.shtml), le 1er janvier est avancé au 31 décembre 2020, le 12 février au 10, et le 1er octobre au 30 septembre. Le compteur commence au 1er janvier UTC. Le [calendrier SCFIS d’époque](https://en.sse.net.cn/eninfo/Bulletin/202012/t20201229_1347474.shtml) reporte au contraire le 15 février au 18 : le lundi naïf aurait anticipé cette édition de **72 h**. À heure entière, retenir 08:00 UTC ou plus tard pour une édition annoncée à 07:05 ; une clôture à 07:00 ne peut pas la voir.

Rejeu `node clock.cjs`. Comparaison d’horloges annoncées ; aucun chiffre d’édition, accusé de réception, ni éventuelle correction tardive encore acquis. Pas de score. Prochaine vérification : obtenir des paires d’éditions contemporaines par route et aligner la période du taux effectivement réglé, pas simplement la date de téléchargement.
