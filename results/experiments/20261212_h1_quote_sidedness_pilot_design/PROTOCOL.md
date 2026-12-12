# H1 — Pilote préinscrit : signes des deux côtés d’une cotation réelle

Suite du [test d’alphabet GRAM](../20261212_gram_quote_sidedness_alphabet/REPORT.md) et du [premier pilote carnet de 80 heures](../20261211_h1_first_directional_quote_pilot/REPORT.md). Les bougies M1 [ne sont pas un substitut](../20261212_h1_m1_traded_range_intersection/REPORT.md). Utiliser exclusivement des observations effectives de meilleur prix d’achat/vente, sans inférer taille, cancels, agressivité ou exécution.

### Admissibilité avant apprentissage
- Archive publique épinglée et digests intégralement vérifiés. Confirmer place et instrument (spot Bitstamp BTC/USD exact ; Binance seulement si instrument et USDT ou conversion explicités, dans un bras séparé). Même benchmark et label Bitstamp. Pré-2022 seulement.
- Confirmer ce que `ts` date, fuseau, instant/bucket, ordre des mises à jour, pas de réagrégation future. Si réception historique ou borne garantie ne sont pas disponibles, classer les cotations comme proxy horodaté ; ne pas présenter une garde arbitraire comme preuve d’absence de fuite, et ne pas entraîner un candidat causal tant que la définition de `ts` n’autorise pas un as-of conservateur au moins pour le bucket clos.
- Chercher par origine les 31 dernières observations sur une grille minute, filtrées strictement avant t, âge maximal 3 minutes au point de sélection et une observation reçue distincte à chaque minute utile ; pas de report d’un niveau absent. Comparer tous les bras sur le même support complet, y compris témoin retardé. Sur cohorte intégrale à l’horizon identique, revenir à CUT hors support. Donner la couverture et attrition par mois et classe. Exiger ≥1 500 heures utilisables TRAIN 2018 et ≥2 000 heures MONITOR 2019, si archive conforme ; pas de sélection d’une période parce que son score convient.

### Variantes figées
Pour 30 transitions sur 31 quotes, en relatif et en signes, en plus de CUT gelé :
1. **Primaire** : moyenne des signes des hausses ou baisses du bid seul, de l’ask seul, des côtés lorsqu’ils s’accordent, et moyenne codée de l’expansion / contraction lorsque les deux côtés s’opposent. Dénominateur 30 pour chaque champ, nul si aucun événement de ce type.
2. **Témoin même budget** : quatre moyennes de signes de milieu seul, de largeur seule, du milieu lorsque les deux changent, et de largeur lorsque les deux changent (même grille).
3. Primaire décalé de sept jours, même calendrier et données effectivement disponibles. Contrôle secondaire de signe quart du temps et correction d’enregistrement de douze minutes, seulement pour sensibilité d’horloge, jamais pour sélectionner le meilleur délai.
4. Si budget permet, deux coordonnées complètes des changements de bid/ask (retours log par côté) standardisées séparément, témoin transformation milieu/largeur après blanchiment commun. Ne pas attribuer à la base ce qui est un changement de régularisation.

Ridge résiduel pénalité 0,1, standardisation TRAIN et intercept zéro comme le tube, cible y−qCUT. Seuil prior CUT non modifié. Primaires : BA, corrections nettes appariées, rappel de chaque classe, témoin standardisé et CI à blocs mensuels 2 000 graine 20261212. Précontrôle : événements d’heure exacte t jamais utilisés ; mutation de données postérieures n’altère aucune entrée ; séparer fraîcheur seule (âge et masque) de tout signal. Une BA supérieure à CUT, supérieure aux témoins et borne de gain positive déclenche une piste exploratoire, pas une preuve indépendante. Validation sur lot indépendant préspécifié seulement après gel ; ne pas utiliser la réserve 2022–26.

**Statut actuel : protocole et fixtures seulement ; aucun score.**
