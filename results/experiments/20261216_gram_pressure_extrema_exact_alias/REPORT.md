# GRAM — Le signe rebond/chute est l’ordre des extrêmes avec gestion des répétitions

Soit R = max(path) − min(path). Aucun rebond ni aucune chute entre deux points ne peut dépasser R. **Un rebond vaut R s’il existe un minimum avant un maximum ; une chute vaut R s’il existe un maximum avant un minimum.** Au moins l’un existe si R>0. S’ils existent tous les deux, rebond et chute sont à égalité. Si R=0, le chemin est plat. Il suffit donc du premier et dernier instant de chaque extrême pour coder exactement le signe ; le calcul des amplitudes ne distingue rien de plus à ce niveau de discrétisation.

| Lecture | Accord avec le signe rebond/chute sur 6 561 chemins |
|---|---:|
| Ordres possibles avec premiers et derniers extrêmes | 100,00 % |
| Ordre des premiers extrêmes seulement | 78,63 % |
| Signe terminal seul | 83,17 % |

Le premier passage est insuffisant dans **1402 chemins non plats** qui atteignent les deux extrêmes dans les deux sens. Exemple : `0 -1 -2 -3 -4 -3 -2 -1 0`. La pression y vaut zéro et non le signe de l’ordre du premier passage. Avec les flottants, le pilote calibre une tolérance de 1e-12 pour l’égalité des déplacements ; cette tolérance peut assimiler en plus des quasi-égalités. Pour le registre, ne pas compter cette pression discrète comme un nouveau mécanisme **si** une règle existante traite déjà les deux ordres et les mêmes clôtures. Le test ne remet pas en cause les scores publiés et ne valide pas de pouvoir prédictif.

[Protocole](PROTOCOL.md) · [Calcul](check.mjs) · [Agrégats](metrics.json).
