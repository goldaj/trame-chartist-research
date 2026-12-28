# Collision de transitions J+1 : découpe distincte, pas de gain

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 60 évaluations historiques. 32805 tests de mode et 262440 contrôles de préfixe, 819 clôtures à durées exactement appariées. Chaque fermeture est irréversible. L'arrivée seule répète un sommet d'arrivée, pas nécessairement le premier sommet du mot.

| Fenêtre | LAST | Dirigé | Non orienté | Sommet | Fixe 4 | Horloge retardée | Token retardé |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 51,635 % | 49,390 % | 48,729 % | 51,387 % | 51,952 % | 52,018 % |
| 2016 | 53,068 % | 49,212 % | 52,555 % | 47,390 % | 52,335 % | 49,753 % | 50,962 % |
| 2017 | 46,597 % | 45,568 % | 45,002 % | 50,120 % | 44,803 % | 54,031 % | 48,963 % |
| 2018 | 44,368 % | 48,216 % | 47,584 % | 48,579 % | 54,241 % | 49,234 % | 54,319 % |
| 2019 | 51,005 % | 56,771 % | 53,001 % | 52,867 % | 50,074 % | 51,770 % | 52,652 % |
| 2020–21 | 57,362 % | 53,731 % | 51,205 % | 49,582 % | 52,162 % | 52,971 % | 50,976 % |

En 2020/21, 166 clôtures dirigées, 200 non orientées, 206 par sommet, 182 fixes et 166 à décalage d'une unité (comptes de différence des cumuls aux extrémités, premier jour non compté). Le token dirigé diffère du non orienté sur 587/731 origines, du calendrier retardé sur 302 ; le contenu frais du calendrier décalé diffère du token retardé sur 202. DIRECTED 53,731 % contre LAST 57,362 %, réparations 64/45, dégradations 43/99 par classe (−33 bonnes réponses nettes), borne appariée descriptive -7,024 points. La borne face à CLOCK-LAG vaut -2,128 points, face à FIX4 -1,945 points : aucune attribution positive au moment de fermeture. En 2019 DIRECTED atteint 56,771 %, mais borne vs LAST −0,584 point, puis dégradation récente. LENGTH 54,831 % en 2020/21 reste inférieur à LAST. Pas de transport ni de gain confirmé.

Le contrôle décalé a les mêmes longueurs que DIRECTED, en décalant la clôture d'une unité après sa connaissance. Sa nouvelle composition est calculée sur les lettres réellement disponibles. Les compteurs de déclenchement du témoin décalé sont seulement ceux de son contenu propre, pas ceux de son calendrier imposé. Pas d'ajustement à ces résultats, réserve 2022–2026 fermée, références CUT/TWIN descriptives non appariées. Aucun prix ni vecteur individuel publié.
