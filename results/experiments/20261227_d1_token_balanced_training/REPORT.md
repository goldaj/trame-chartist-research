# Équilibrage du poids des mots — J+1

**Verdict : pondérer les runs modifie la règle apprise, mais ne valide pas de gain durable.** Les mots sont les runs fermés ou encore en cours de signe identique. Un mot reçoit le même poids total dans RUN-W, à longueur observée dans TRAIN (dernier mot censuré, pas de durée future). AGE-W inverse l'âge causal, SHIFT-W tourne les poids de trente observations TRAIN. Dans tous les cas chaque origine de test compte à égalité et le seuil reste la prévalence TRAIN non pondérée.

| Fenêtre | LAST | HAZARD | AGE-W | RUN-W | SIGN-W | SHIFT-W |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 % | 45.584 % | 45.401 % | 55.459 % | 55.941 % | 50.455 % |
| 2016 | 53.068 % | 50.897 % | 50.897 % | 53.068 % | 53.068 % | 51.786 % |
| 2017 | 46.597 % | 46.766 % | 46.766 % | 46.597 % | 46.597 % | 47.319 % |
| 2018 | 55.632 % | 49.596 % | 49.596 % | 55.632 % | 55.632 % | 51.316 % |
| 2019 | 51.005 % | 49.330 % | 49.330 % | 51.005 % | 51.005 % | 52.018 % |
| 2020–21 | 57.362 % | 56.001 % | 56.001 % | 57.362 % | 57.362 % | 54.068 % |

**Conclusion.** RUN-W dépasse le HAZARD non pondéré en 2020/21 (57,362 vs 56,001), mais RUN-W et SIGN-W reproduisent exactement LAST sur cinq fenêtres 2016–2020/21 (zéro changement chacune). 2015 : RUN-W 55,459 % contre LAST 44,059 %, borne +2,891 pp ; SIGN-W 55,941 %, borne +3,460. Ce dernier change toutes les décisions de LAST (365/365) : le résultat est essentiellement un changement d'orientation du signe sur une fenêtre au témoin faible, non un gain de grammaire de durée. L'avantage ne se reproduit pas en 2016–21. AGE-W égale presque partout le risque uniformément pondéré. SHIFT-W est plus faible en 2020/21 (54,068 %). Dans ce lot TRAIN compte 2915 observations, 1474 runs admissibles ; la pondération à mot égal diminue l'effectif de Kish à 2111,1, et peut changer le poids relatif des transitions de fin de mot : il ne s'agit pas de nouvelle information. Ne pas optimiser la pondération à partir du résultat MONITOR.

Protocole avant fit `acb437ff3e82cb31a2b540e443788fe4291faddd`. Deux sorties V8 identiques en 3,65 s. Contrôles FNV, grille, split, préfixes, poids total de chaque mot avant normalisation et rotation placebo PASS. 36 bras/replays non indépendants. Les agrégats donnent changements, réparations, dégradations, effectifs Kish et replis, pas les poids par cas. Reproduction : node runner.js <CSV strictement lignes 1–3654 LF final>. TWIN historique non apparié, aucun 60% confirmé, aucune réserve ni promotion, ni conseil financier.
