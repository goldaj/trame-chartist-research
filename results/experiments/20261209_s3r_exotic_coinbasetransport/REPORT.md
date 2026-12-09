# H1-897 · COINBASETRANSPORT

**Une classe locale peut être certifiée sur chaque place sans être la même d’une place à l’autre.** Sur deux semaines figées d’avril 2019 et de février 2021, 10 nouveaux fichiers et deux fichiers réutilisés ; deux journées 2019 non obtenues, aucun retry. Environ 470 Kio de nouveaux téléchargements. Les 114 heures entièrement réagrégées côté Coinbase en 2019 et les 168 en 2021 correspondent toutes aux cinq champs H1 natifs ; cela ne valide pas les heures dont il manque des minutes.

| Semaine | Horaires origine/arrivée sur les deux places | Fenêtres 30 min strictes → tolérantes | Même classe dans les fenêtres tolérantes |
|---|---:|---:|---:|
| Avril 2019 | 165 | 86 → 113 | 55 / 113 (48,7 %) |
| Février 2021 | 167 | 162 → 166 | 93 / 166 (56,0 %) |

Classes : corps positif, corps négatif, mèche positive ou mèche négative, suivant DIAMONDSEAL. Le budget des minutes Coinbase absentes reste adversarial, pas imputation ; les lignes Bitstamp présentes à volume nul ont une contribution nulle connue par définition du token. Dans ces fenêtres autorisées, toutes les classes sont certifiées sur chaque place, même avec le budget conservateur, mais elles ne coïncident que dans **148/279** cas (53,0 %). Sur le lot strict : 131/248 (52,8 %). L'écart absolu médian des âges de fermeture est 1 min dans chaque semaine. Une classe n'est pas une direction du cours et il ne s'agit pas d'une estimation du hasard ou d'une preuve de mauvaise qualité de l'archive : les carnets et les trajectoires locales peuvent simplement différer.

Les fenêtres de 2019 et 2021 sont beaucoup plus alimentées que les deux semaines pré-2017 ; on ne suppose pas ce niveau de support en entraînement ancien. Ne pas traiter les heures de deux places comme indépendantes. [Protocole avant acquisition](PROTOCOL.md) · [Code](../../../research/token_grammar/coinbasetransport_h1_897.py) · [Agrégats et empreintes](metrics.json). Deux audits identiques, aucun ajustement ni accès à la réserve. Avec DuckDB 1.4.3 et les caches, depuis la racine : `python research/token_grammar/coinbasetransport_h1_897.py audit CACHE /tmp/trame-cbtransport.json`.
