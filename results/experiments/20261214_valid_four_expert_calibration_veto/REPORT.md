# VALID · Vérifier en calibration protège mieux que le seuil brut, sans gain confirmé

FIT 2017, calibration chronologique 2018, MONITOR 2019–21. Une bascule peut être choisie à chaque origine mais n’est autorisée par le modèle prudent que si la zone obtenait une borne basse de gain positive en 2018, avant le suivi.

| Bras | H+1 | J+1 |
|---|---:|---:|
| CUT/TWIN | 55,964 % | 55,062 % |
| Routage seuil .5 | 52,733 % | 50,906 % |
| Autorisation sur gain de calibration positif | 55,964 % | 54,204 % |
| Autorisation sur borne basse positive | 55,964 % | 54,204 % |
| Oracle autorisé à chaque origine (réponses connues) | 89,226 % | 88,211 % |

H+1 : aucune zone ne passe, la référence est conservée. J+1 : la seule zone autorisée en 2018 (105 cas, +3,776 points mais borne +0,070, sans correction simultanée) donne ensuite **126 réparations / 135 nuisances**. La calibration temporelle évite certaines pertes par rapport au seuil .5, mais ne rend pas le signal transférable. De plus le menu sans labels et les dédoublonnages sont définis sur 2017–18 ensemble : la séparation vaut pour le **routeur**, pas une validation indépendante de tout le pipeline. Aucun modèle promu. Réserve fermée. Rejouer `python run.py RACINE_ARTEFACTS REGISTRY_JSON MAP_JSON`.
