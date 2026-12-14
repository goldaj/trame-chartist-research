# VALID · Le volume des dernières minutes ne sait pas choisir CENSOR

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

Sur les mêmes **2 027 / 1 829 désaccords** en 2020/21, le volume relatif et la participation signée par bougie donnent une AUROC **0,500 / 0,525** sur le bloc récent, contre **0,497 / 0,494** pour le bloc précédent. Le signe de bougie ne mesure pas un flux agressif échangé.

| Règle volume récente | 2020, 8 760 h | 2021, 8 760 h |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| P90 fixé en TRAIN | 56,726 % (27/36) | 53,751 % (4/9) |
| Meilleurs 10 % par score de l’année (diagnostic) | 56,343 % | 53,753 % |
| Meilleurs 25 % par score de l’année (diagnostic) | 56,236 % | 53,841 % (229/228) |

Le faible résultat positif du quota 25 % en 2021 est diagnostique, non déployable (scores du bloc complet nécessaires), et **20,87 %** des rotations le rejoignent à volume local égal. L’amélioration isolée de l’AUROC récente en 2021 ne se convertit pas en bonnes décisions au seuil appris. Ne pas combiner prix/volume après avoir vu cette année sans geler auparavant une comparaison indépendante. On conserve CENSOR comme diagnostic de possibilité de réparations, pas comme routeur validé. Aucun BTC réservé.

Rejeu : `python check.py CUT54.npz CENSOR115.npz DOSSIER_BITSTAMP_M1` (empreintes dans le code). Aucun cours ni prévision unitaire publiée.