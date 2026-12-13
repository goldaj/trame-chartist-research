# J+1 — Le niveau et la variation du NFCI ne battent pas l’âge du bulletin

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)

| Bras gelé après TRAIN 2017–18 | BA sur les mêmes 1 096 jours 2019–21 | Brier | Réparées / dégradées vs TWIN |
|---|---:|---:|---:|
| TWIN | **55,103 %** | 0,247491 | — |
| Âge et phase hebdomadaire | 53,936 % | **0,246990** | 143 / 154 |
| Âge, niveau et variation NFCI | 53,173 % | 0,248338 | 176 / 180 |

Le contenu ajoute **−0,763 point** contre l’âge seul (IC descriptif apparié par blocs 28 j **[−3,172 ; +1,580]**). Il répare même plus de jours qu’il n’en dégrade face à l’âge (130/123), mais détériore la précision équilibrée : les erreurs ne portent pas le même poids selon la classe. L’âge améliore légèrement Brier sans améliorer la direction. Le repère 55,103 % concerne ce sous-ensemble, pas les 1 826 jours du repère global. Protocole négatif pour ces deux champs et ce décodeur ; ni preuve générale contre NFCI ni raison de retoucher les seuils sur ce lot.

Couverture en 2019–21 : **1 071/1 096 jours, 157 dates d’édition** ; TRAIN 696/730, 102 dates. Les autres jours gardent la probabilité TWIN exactement. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py ARCHIVE_LOCALE_TWIN EXPORT_ALFRED` ; deux résultats identiques, empreintes vérifiées, aucune prédiction par cas ni observation de réserve publiée ou utilisée.
