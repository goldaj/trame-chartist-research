# WORLD — Gardes de réception sous-seconde : audit historique non exécuté

Les deux requêtes sur les dates fixées avant collecte (1er avril 2020 et 1er novembre 2021) ont produit des fichiers de 0 octet, rejetés par le contrôle gzip. **Aucune heure évaluée, aucun constat sur les délais**. Le résultat ne permet pas de trancher entre indisponibilité à la source et réponse vide sur le chemin d'accès ; ne pas assimiler cela à zéro transaction ni remplacer discrètement les jours.

Le contrôle synthétique passe : à prix identique, la clôture et tout OHLC sont stables à +100 ms, mais pas le volume. Le volume retrouve sa valeur finale à +250 ms dans cet exemple construit. Ce n'est pas une mesure empirique. Le précédent audit [des trois dates](../20261215_world_bitstamp_receipt_skew_audit/REPORT.md) reste valable sur son seul périmètre.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Contrôle autonome : `python check.py fixture`.
