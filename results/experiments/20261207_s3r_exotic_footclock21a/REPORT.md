# H1-270 — FOOTCLOCK21A : 25 rapports CFTC sur 26 rapprochés

Sur le premier semestre 2021, 25 états CME Bitcoin 133741 correspondent à une archive officielle TFF Futures Only avec date de situation, tableau, positions et pied `Updated` vérifiés. Retards éditoriaux : 2 jours (2), 3 jours (22), 6 jours (1). Un trou de 14 jours entre états acceptés persiste : l'archive du 12 janvier a renvoyé une erreur réseau, non réessayée par le collecteur. **Cumul séquentiel jusqu'au 30 juin : 165/169** (97,63 %).

Le seuil documentaire de 90 % est franchi. Le pied éditorial n'établit ni la première minute disponible ni l'historique des révisions. Le futur test devra conserver le trou, retarder d'au moins un jour calendaire NY après le pied, et comparer avec un jour supplémentaire. Aucun fit, prix ou cible BTC consulté dans ce lot ; CUT reste la référence horaire (55,714 %). Prochain lot documentaire : juillet–décembre 2021, séparé du premier ajustement éventuel.

Protocole avant collecte : `693cda0fa05e31fd7abf42b2df5526e3a590b58d`. Contrôles de parsing exécutés ; seconde lecture sur le cache identique. Commande : `python -m research.s3r_exotic.footclock21a_h1_270 --out exotic270` (ajouter `--fetch` uniquement pour acquérir les pages officielles manquantes). [Métadonnées, sources et empreintes](metrics.json), sans diffusion des pages ni des positions brutes.
