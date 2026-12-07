# H1-334 TAPEBRAKE — point de revue de la bande Binance

[Protocole](../../../research/s3r_exotic/PROTOCOL_334_TAPEBRAKE.md) · [Code](../../../research/s3r_exotic/tapebrake_h1_334.py) · [Mesures](metrics.json)

**88,37 MiB** chargés sur 192, 103,63 restants. 17 dates TRAIN et 6 MONITOR (391 et 138 origines au maximum). Minimum restant : 15 TRAIN et 4 MONITOR. Dix-neuf jours au coût moyen ou médian représenteraient ~79,95 MiB, 112,06 au p90, et 152 à 8 MiB chacun. La dépense moyenne par jour qualifié doit rester sous 5,45 MiB : faisable au coût observé, non garanti, avec risque de sous-représentation des journées chargées.

Point de revue effectué avant le prochain ZIP, qui peut porter le total jusqu’à 96,37 MiB en pire cas. Autoriser scientifiquement une seule date prévue au prochain lot (21 février 2019), écrire le coût réellement observé avant de regrouper des dates ; aucun changement de la limite 8/192 MiB ni des portes, ni réessai. Deux lectures locales identiques. Aucun réseau ni modèle dans cet audit.
