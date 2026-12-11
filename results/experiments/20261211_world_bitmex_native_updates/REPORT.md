# BitMEX natif : nouvelle échéance et nouveau taux arrivent séparément

Six tranches d'une minute autour des échéances, le 1er juin 2019 et le 1er novembre 2021. Les [messages natifs archivés par Tardis](https://docs.tardis.dev/api/http-api-reference) séparent `funding` (échéance payée) d’`instrument` (état en cours, mises à jour partielles). Réception horodatée à l'entrée de l'archive, aucune ligne hors minute.

Sur **912 lignes instrument**, **six** modifient le champ d'échéance et **neuf** transportent le taux. **Aucune** ne modifie les deux ensemble. Dans les cinq minutes où un nouveau taux est observé, tous ses messages arrivent après le message de nouvelle échéance, jusqu'à **36,066 s** plus tard. Sur l'autre minute, aucun nouveau taux n'est observé. Les six messages de paiement documentent une échéance déjà atteinte ; ils ne renseignent pas le prochain taux. Cela confirme l'asynchronisme des champs derrière le [ticker normalisé](../20261211_world_bitmex_rollover_field/REPORT.md), sans prétendre attribuer avec certitude chaque variation à un événement économique ou à une normalisation.

**Règle proposée :** ouvrir un état « taux non resynchronisé » à chaque nouvelle échéance, conserver la provenance et l'âge de chaque champ, et ne pas traiter le taux antérieur comme une observation du nouveau compartiment. Absence de mise à jour ne signifie pas taux à zéro ; si un taux reste inchangé et n'est pas réémis, l'état peut rester inconnu sans snapshot de confirmation. Une minute de garde peut servir à comparer, sans garantir la resynchronisation. Aucun modèle ni score.

Rejouer `python audit.py cache` puis `python order.py cache/*.ndjson`. L'API exige `Accept-Encoding: gzip`. Les empreintes SHA-256 sont émises avec les comptages ; données brutes non redistribuées.
