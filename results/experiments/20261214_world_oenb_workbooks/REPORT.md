# OeNB · Cinq liens retrouvés, aucun des cinq fichiers n’est récupérable par ces deux routes

[Protocole](PROTOCOL.md) · [Sonde](pull.sh) · [Liens sources et archive du portail](../20261214_world_oenb_portal_links/REPORT.md)

| Route | Réponses KW21–25 | Classeurs valides |
|---|---|---:|
| URLs actuelles OeNB | 5 × HTTP 404, 80 934 octets, HTML malgré le type MIME XLSX | 0/5 |
| Rejeu brut Wayback au repère du portail | 5 × HTTP 404, 4 739 octets, HTML | 0/5 |
| Autre KW24, [lien du communiqué](../20261214_world_oenb_gdp_release/REPORT.md) | Classeur déjà qualifié et empreinte revérifiée | 1 |

Réexécution : `bash pull.sh repertoire`, puis vérifier signatures et HTTP avant toute lecture. Pour le second essai, préfixer l’URL source dans le script par `https://web.archive.org/web/20200626093023id_/`. Empreintes des réponses **HTML** directes : `8e6fcb83c50fde307198d7466b18b0c2c9da295a6ae856a590b933ca87d7b138` pour KW21, KW22, KW24 et KW25 ; `84ea2b3053077d4833c6e1fa2ff585b11230c9e2c451d20a7a150269159454b8` pour KW23. Classeur valable du communiqué : `d7ee6fea5838bd56150beb1debf5dba264d721cb7bb8c3083069f101e3626cd0`.

Pas de comparaison de révision possible, et l’identité des deux liens KW24 ne peut pas être établie. On ne compte pas les téléchargements HTML comme éditions, ni le repère du portail comme heure de réception des classeurs. Le rejeu ponctuel ne prouve pas l’absence d’autres captures ; prochaine piste : chercher les communiqués qui joignaient leurs propres classeurs, comme la route KW24 qui fonctionne. Aucun BTC lu, aucun fit, réserve fermée.