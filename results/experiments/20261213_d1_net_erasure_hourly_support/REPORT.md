# J+1 · Le double cycle net horaire ne couvre aucune erreur TWIN

Sur **1 826 jours**, les douze bougies H1 sont complètes à chaque origine admissible. Le certificat net ne ferme qu’**une fois**, à la même origine que le témoin sans annulation, et TWIN y était déjà correct. Le plafond de correction reste **54,521 %**, exactement la référence : pas d’ajustement.

| Règle | Émissions | Erreurs TWIN accessibles non-hausse / hausse | Plafond hypothétique |
|---|---:|---:|---:|
| Premier cycle net simple | 1 137 | 220 / 297 | 82,676 % |
| Résistance au retrait d’un arc net | 1 | 0 / 0 | 54,521 % |
| Premier sens par paire, sans annulation | 1 | 0 / 0 | 54,521 % |
| Résistance après permutation | 0 | 0 / 0 | 54,521 % |

Le cycle simple indique seulement des origines éligibles : son plafond généreux n’indique **aucun pouvoir de sélection**. Allonger à douze lettres et changer d’unité n’a pas résolu le déficit du certificat robuste déjà observé à H+1. Porte fermée pour un sélecteur dépendant de ce certificat sur ces cohortes, pas pour toute grammaire de cycle.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Contrôle UTC passé et deux sorties identiques. Rejouer : `OPENBLAS_NUM_THREADS=1 python run.py <Bitstamp-H1> <TWIN>`. Réserve fermée ; les branches n’ont produit aucune prévision nouvelle.
