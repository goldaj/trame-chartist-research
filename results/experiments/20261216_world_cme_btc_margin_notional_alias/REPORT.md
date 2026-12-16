# WORLD — Pour le BTC, une marge en dollars n’est pas le taux de marge

## Contrôle de provenance, sans modèle

Deux avis originaux de 2021 donnent une baisse de taux pour les futures Bitcoin standard CME. La [série historique BTC](https://www.cmegroup.com/clearing/risk-management/files/BTC-2020-to-present.pdf) donne un montant unitaire, qui évolue aussi en fonction de la valeur du contrat. Vérification sur le premier rang `BTC-01`, sans traiter ce rang comme une maturité contractuelle fixe entre les deux épisodes.

| Avis (date sur la page → date d’effet) | Taux de maintien indiqué | Variation relative du taux | Variation relative du montant historique BTC-01, veille → date d’effet | Variation du notionnel implicite si même convention de maintien |
|---|---:|---:|---:|---:|
| [21-170](https://www.cmegroup.com/notices/clearing/2021/05/Chadv21-170.html) (6 → 7 mai) | 38 % → 35 % | −7,89 % | −5,30 % | +2,81 % |
| [21-459](https://www.cmegroup.com/notices/clearing/2021/12/Chadv21-459.html) (9 → 10 déc.) | 35 % → 32 % | −8,57 % | −7,01 % | +1,71 % |

Sources des montants de marge (pas de prix) : [mai, p. 366](https://www.cmegroup.com/clearing/risk-management/files/BTC-2020-to-present.pdf#page=366) et [décembre, pp. 336–337](https://www.cmegroup.com/clearing/risk-management/files/BTC-2020-to-present.pdf#page=336). Calcul en [code autonome](check.mjs) : variation du taux, variation du montant et variation de `montant/taux`. Le dernier ratio est un diagnostic d’alias, pas une preuve de rapprochement à un règlement exact. L’archive rétrospective n’explicite pas dans son en-tête le profil initial/maintien utilisé. Ne pas adopter le ratio comme substitut au prix.

Le [tableau de mai, p. 2](https://www.cmegroup.com/notices/clearing/2021/05/Chadv21-170.pdf#page=2) montre la même baisse pour le Micro BTC, et une baisse distincte de l’Ether. BTC et Micro BTC ne comptent alors pas comme deux annonces indépendantes. L’[avis de cotation](https://www.cmegroup.com/notices/clearing/2021/04/Chadv21-121R.html) situe le premier jour du Micro au 3 mai 2021 ; le rapport de taille 1/50 interdit de comparer leurs montants bruts. Le [tableau de décembre, p. 3](https://www.cmegroup.com/notices/clearing/2021/12/Chadv21-459.pdf#page=3) distingue taux initial HRP et taux de maintien.

## Décision pour le token monde

Coder `taux de maintien`, `initial HRP` si nécessaire, `annonce` et `prise d’effet` séparément. Éviter la variation du montant comme mesure indépendante du BTC : à taux égal, elle peut réintroduire le prix sous un autre nom. L’archive est datée par séance, sans heure de publication ; en mai l’avis dit que l’effet est après fin de journée, sans reçu d’origine. Donc pas de branche H+1 ni J+1 tant qu’une disponibilité n’est pas bornée et un historique d’avis plus large n’est pas constitué. Les deux exemples ne mesurent aucun effet directionnel. Réserve fermée.
