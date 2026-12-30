# Hiérarchie compacte J+1 : support et stabilité chronologique

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 366/366 BA parent identiques, 54 nouveaux essais et 420 scores/rejeux ; 54 triplets synthétiques et 756 préfixes, deux replays exacts 20,959/21,387 s. Trois catégories C (compte ternaire), B (relation des corps), O (recouvrement) conditionnées par LAST ajusté. CBO et COB ont exactement la même information complète et changent la priorité de repli seulement. Les deux moitiés de CAL sont strictement antérieures à MONITOR ; aucun réglage après résultats.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 | Borne delta LAST récente |
|---|---:|---:|---:|---:|---:|---:|---:|
| COMP-C | 54.763% | 52.573% | 48.944% | 49.281% | 46.601% | 50.093% | -11.540 pts |
| COMP-CB | 53.585% | 52.582% | 47.425% | 50.014% | 46.867% | 50.093% | -11.540 pts |
| COMP-CBO | 51.076% | 50.980% | 51.776% | 48.938% | 45.803% | 51.800% | -9.234 pts |
| COMP-BACKOFF | 50.793% | 52.573% | 50.886% | 50.272% | 46.601% | 51.803% | -8.982 pts |
| COMP-COB | 50.777% | 52.573% | 50.886% | 50.272% | 46.601% | 51.325% | -9.437 pts |
| COMP-STABLE | 51.277% | 50.046% | 55.278% | 50.272% | 46.367% | 56.550% | -2.017 pts |
| COMP-STABLE-SWAP | 48.550% | 50.046% | 55.278% | 50.240% | 46.367% | 57.362% | 0.000 pts |
| COMP-STABLE-LAG7 | 48.466% | 50.714% | 46.044% | 51.219% | 44.089% | 52.438% | -8.978 pts |
| COMP-STABLE-SHIFT | 43.611% | 51.392% | 48.182% | 52.280% | 45.754% | 47.054% | -15.099 pts |


**La stabilité réduit les changements nuisibles mais ne crée pas de signal.** Sur 731 jours récents, BACKOFF 51,803 % (119R157D), borne −8,982 LAST. STABLE remonte à 56,550 % (13R22D), borne −2,017 LAST, +0,203 COUNT, +0,299 retard, +4,888 shift, mais ne transporte pas en 2019 (46,367 %, b−7,885 LAST). Profondeurs STABLE : 450 repli LAST, 137 C, 53 CB et 91 CBO. Le témoin STABLE-SWAP revient exactement à LAST 57,362 %, 0 changement malgré 246 origines à profondeur non nulle ; les deux règles sont donc différentes, sans gain robuste de l'ordre. C et CB produisent exactement le même vecteur récent malgré support distinct. Les cinq bras sans stabilité ont au moins 247 changements ou 348 pour C/CB. 8/54 b positives LAST (7 en 2015 et témoin shift 2016), 0/54 LAST+COUNT, 0/54 ≥60%. Aucun gain confirmé. La règle stable réduit les risques d'une table trop dispersée mais perd de la capacité ; l'étape suivante nécessite information différente ou une preuve de généralisation sur TRAIN/CAL, non un ajustement sur ce MONITOR. Réserve fermée.
