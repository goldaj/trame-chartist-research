# Ambiguïté des squelettes OHLC J+1

48 ajustements / évaluations, 336 fixtures entières exactes, deux replays JS identiques. CSV D1 Bitstamp pré-2022 épinglé, empreinte et cohérence OHLC vérifiées. [Protocole avant résultat](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).

| DEV | Jours | Ambigus | LAST | RANGE | BODY | HIGH-FIRST | LOW-FIRST | AMBIG | LAG | MIN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 103 | 44,059 | 48,359 | 44,059 | 45,342 | 48,625 | 45,489 | 49,446 | 49,908 |
| 2016 | 366 | 99 | 53,068 | 47,289 | 46,337 | 52,418 | 51,557 | 52,491 | 50,238 | 52,491 |
| 2017 | 365 | 116 | 46,597 | 48,398 | 47,699 | 47,285 | 48,795 | 48,133 | 49,396 | 48,133 |
| 2018 | 365 | 119 | 55,632 | 51,110 | 51,463 | 52,337 | 54,704 | 52,337 | 48,737 | 52,796 |
| 2019 | 365 | 96 | 51,005 | 50,012 | 48,301 | 53,334 | 52,868 | 53,334 | 52,401 | 55,143 |
| 2020–21 | 731 | 237 | 57,362 | 50,023 | 53,477 | 48,080 | 51,227 | 48,080 | 53,655 | 49,245 |

La propriété mathématique vérifiée est min=2R−B et max=2R+B, où R=H−L et B=|C−O| en logarithmes de prix. Ce sont deux squelettes monotones hypothétiques ; le plus long ne borne pas la longueur d'un chemin réel oscillant. Le champ n'ajoute pas une observation de l'ordre intrabarre : il encode une interaction corps/étendue/seuil antérieur. Les deux squelettes désignent 237 origines discordantes sur 731 récentes, le champ AMBIG diffère du retard sur 451.

En 2020/21, AMBIG 48,080 % contre LAST 57,362 %, 217 réparations et 270 dégradations, borne −15,052 points. Même BA et nombres de réparations/dégradations que HIGH-FIRST, ce qui ne suffit pas à prouver identité des vecteurs. MIN 49,245 %, RANGE 50,023 %, BODY 53,477 %, tous sous LAST. La variante MIN 55,143 % en 2019 n'a pas de borne positive vs LAST ou le retard et ne se transporte pas. Aucun gain robuste.

Limites : seuil causal mais déterministe, OHLC ne révèle ni ordre réel ni activité intrabarre ; pas de vecteur TWIN apparié, données et DEV historiques réutilisés. Ne pas retuner. Aucun prix brut, poids, prévision individuelle ni conseil de placement publié. Réserve fermée.
