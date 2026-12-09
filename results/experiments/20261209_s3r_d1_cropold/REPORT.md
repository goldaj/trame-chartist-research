# D1-740 · CROPOLD — les premières éditions agricoles remontent bien à 2013

Quatre éditions originales de l’USDA avant 2017, en complément de [CROPCLOCK](../20261209_s3r_exotic_cropclock/REPORT.md). Les stocks de fin sont rapportés à l’usage total US de la même campagne, pour le maïs et le soja. Dans les deux paires, les anciennes colonnes de la nouvelle édition recoupent exactement les chiffres de l’édition précédente disponible.

| Paire de publications | Écart réel | Maïs, stocks/usage | Soja, stocks/usage |
|---|---:|---:|---:|
| [522, sept. 2013](https://esmis.nal.usda.gov/sites/default/release-files/3t945q76s/08612n84m/3f4625866/wasde-09-12-2013.pdf) → [523, nov. 2013](https://esmis.nal.usda.gov/sites/default/release-files/3t945q76s/9k41zd93b/vt150j74d/wasde-11-08-2013.pdf) | 57 j | 14,64 → 14,57 % | 4,78 → 5,24 % |
| [557, sept. 2016](https://esmis.nal.usda.gov/sites/default/release-files/3t945q76s/zk51vh08d/2r36tx925/wasde-09-12-2016.pdf) → [558, oct. 2016](https://esmis.nal.usda.gov/sites/default/release-files/3t945q76s/4b29b639f/9306sz72b/wasde-10-12-2016.pdf) | 30 j | 16,47 → 15,97 % | 8,99 → 9,63 % |

Les rapports ne partagent pas nécessairement la même direction : les deux paires anciennes voient le ratio maïs baisser pendant que le ratio soja monte, alors que les deux paires tardives de CROPCLOCK étaient concordantes. En 2013, les stocks de maïs **montent** en niveau (+1,73 %), mais l’usage prévu monte davantage (+2,17 %), d’où un ratio qui baisse de **0,064 point**. Ce n'est pas un mouvement de prix. La première page du rapport de novembre indique qu’**octobre 2013 n’a pas été publié** ; avec janvier 2019, cela fait deux trous officiels à garder en tant que tels. Ne pas injecter deux événements de publication à partir de deux produits dans un même rapport.

Date attestée par l’édition, heure historique non vérifiée. Le fichier fixe comme prudence le lendemain à 00 h America/New_York, soit 04:00 UTC pour les trois dates d’été et 05:00 UTC en novembre 2013. Avant de tester, étendre les séries au-delà de ces quatre transitions isolées, étiqueter les absences et les changements de campagne. **Aucune cible, aucun ajustement, aucun nouveau score ou grammaire.**

[Protocole](PROTOCOL.md), [code de vérification](../../../research/token_grammar/cropold_d1_740.py), [agrégats et empreintes](metrics.json). Deux extractions exactes. Fournir les quatre PDF officiels nommés d'après le numéro d’édition, puis `PYTHONPATH=$PWD python research/token_grammar/cropold_d1_740.py dossier`.
