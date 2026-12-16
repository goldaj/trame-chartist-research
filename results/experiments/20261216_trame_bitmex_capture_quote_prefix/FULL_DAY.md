# XBTUSD : vérifier une journée complète avant un test H+1

Qualification réelle, 1er novembre 2021 UTC, BitMEX XBTUSD, [CSV Tardis en ordre de capture](https://docs.tardis.dev/downloadable-csv-files). Téléchargement public du premier jour du mois, fichier gzip complet de 10 051 442 octets, empreinte `cd2987f5a3ef2b5a4cba53362bd2e1a2ae1e35945e420defa49280e81bcc4fdb`. Le préfixe de ce jour avait déjà montré de vraies ambiguïtés si on perd l'ordre des lignes.

- **1 072 178** cotations cohérentes, **24 heures renseignées** (24 427 à 94 960 cotations par heure), aucune régression d'horodatage local dans l'ordre archivé. **4 444** paires adjacentes ont le même horodatage local.
- Les deux champs horodatés sont égaux sur toutes les lignes. Cette redondance ne mesure pas un délai de livraison nul : elle interdit de séparer ici deux horloges indépendantes.
- Pour chaque heure, calculer le signe de l'OFI en ordre de capture, uniquement sur les transitions internes à l'heure. Retirer la dernière minute laisse les **24 signes** inchangés ; retirer les cinq dernières minutes en change **2 sur 24**. Ces marges sont des témoins fixes, pas des estimations de délai. Aucune valeur de prix futur ni étiquette n'a été lue.

La couverture d'une journée et la robustesse partielle du signe plaident pour un essai H+1, mais ni ce décompte ni les 154 groupes du premier préfixe ne mesurent un avantage prédictif. Avant test, figer un lot de jours pré-2022, la marge principale, le traitement de l'absence de cotations et le témoin de fraîcheur. Rejouer avec `python3 day-audit.py <XBTUSD.csv.gz>`; [sortie agrégée](day-metrics.json). Ne pas redistribuer le carnet brut.
