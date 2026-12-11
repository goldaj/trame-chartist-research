# VALID · Les onze fenêtres du diagnostic horaire ne touchent pas leurs cibles

Vérification des **11** formules et blobs publics H1-1316–1326 : toutes les fenêtres M1 se terminent **deux heures avant l’origine** (trois heures avant la clôture cible), que leur durée soit 180 ou 192 minutes. Elles ne lisent donc pas l’heure à prédire. Le test modifié à cinq minutes de la **cible**, pas de l’origine, est refusé. Huit copies locales avaient un saut de ligne final supplémentaire ; l’horloge et le reste du code correspondent.

Ce contrôle cible les 11 expériences du diagnostic de plateau ; il ne valide pas les autres sources ou l’intégralité du dépôt. Deux lectures privées identiques, blobs publics vérifiés et réserve fermée. [Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_h1_recent_window_clock_audit.py) · [Métriques](metrics.json)
