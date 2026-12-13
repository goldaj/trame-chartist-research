# GRAM — Quand les votes par paires tournent en rond

Sur les **7 776 mots** équiprobables de longueur cinq (six classements stricts par date), **540** finissent sur une majorité intransitive (6,94 %) et **144** (1,85 %) en avaient déjà une de même orientation à l'âge trois. Ces pourcentages sont des comptes de construction, pas des fréquences de marché. Inverser le mot change le certificat signé sur 240 mots. Échanger B avec C inverse toujours son signe et ne change jamais sa présence. Aucune confirmation n'est émise avant le cinquième symbole ; les 7 776 substitutions du dernier symbole par un manque neutralisent toutes le certificat.

| Comparaison à durée cinq | Sans certificat | Avec certificat |
|---|---|---|
| Sommes des rangs identiques (4,5,6), rangs 0,1,2 | ABC ABC ABC CBA CBA | ACB BAC CBA ACB BAC |
| Même sac ET même majorité finale | ABC ABC BCA BCA CAB | ABC BCA CAB ABC BCA |

Le second témoin isole bien l'ordre du préfixe : changer seulement l'ordre conserve le contenu et le cycle final, pas la persistance. Ne pas lire « trois actifs haussiers » dans ce symbole : il s'agit d'une géométrie des rangs. Le faible taux sous mots uniformes suggère de mesurer la couverture et le nombre de épisodes réellement distincts avant un ajustement ; des fenêtres chevauchantes ne rendraient pas ces épisodes indépendants.

[Protocole](PROTOCOL.md) · [Code](fixture.js) · Reproduction : `node fixture.js`. Calcul JavaScript exécuté sur la même énumération, sans jeu de marché ni réserve. Aucun score H+1/J+1.
