# Premier auto-bord : le bord long était impossible dans le token émis

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json) · [J+1](../../../results/experiments/20261228_d1_self_border_clock/REPORT.md) · [H+1](../../../results/experiments/20261228_h1_self_border_clock/REPORT.md)

**Certificat structurel.** Soit un mot de longueur n et un bord exact non chevauchant de longueur k≥3. Ses deux premières lettres sont répétées aux positions n−k+1 et n−k+2. Le préfixe de longueur n−k+2 contient donc un bord exact de longueur 2, non chevauchant et admissible car n≥2k, donc n−k+2≥5. Cette longueur est strictement plus courte que n. Un parseur qui ferme dès qu'un bord non chevauchant de longueur ≥2 apparaît ne peut donc jamais fermer sur un bord exact ≥3, même au plafond. L'argument s'applique également à son propre bord antipodal. Il ne s'applique pas au bord miroir : le mot [-1,-1,1,1,-1,-1] ferme en miroir à 6 avec k=3. Pour ANTI et MIRROR le contenu canonique reste le bord *exact*, distinct de leur déclencheur et potentiellement long.

| Alphabet | Mode | Champs légaux (durée, signe net, classe du bord exact), sur 45 nominaux | Occurrences synthétiques de bord exact ≥3 |
|---|---|---:|---:|
| binaire | repeat | 16/45 | 0 |
| binaire | mirror | 28/45 | 14 |
| binaire | anti | 19/45 | 28 |
| binaire | fixed | 6/45 | 0 |
| ternaire | repeat | 18/45 | 0 |
| ternaire | mirror | 36/45 | 186 |
| ternaire | anti | 32/45 | 236 |
| ternaire | fixed | 6/45 | 0 |

BORDER ternaire n'autorise que 18/45 champs (40 %), dont classe ≥3 impossible. Pour n<8 la classe vaut toujours 2 ; au plafond, 0 ou 2. Le champ code essentiellement le déclenchement au plafond, pas une nouvelle granularité de répétition. Au maximum 36/90 cellules après ajout de LAST, sans affirmer que toutes sont réalisables. FIX4 n'autorise que 6 champs. Les trois horloges exact/miroir/antipode ont **exactement les mêmes histogrammes de première longueur** sur les 256 mots binaires et 6 561 mots ternaires, mais diffèrent sur 120/240 mots binaires et 2 592/3 888 ternaires. Ce constat est borné aux alphabets et plafond ici ; ne pas assimiler histogramme identique à calendrier identique ni à fréquence de marché.

6 817 mots, 83 638 contrôles, dont 1 834 implications de préfixe. Deux sorties identiques. Aucune donnée ni fit. Le prior nominal précédent inclut masse dans des cellules impossibles ; une future correction à masse totale égale doit conserver les mêmes cibles et contrôles, sans retuning. Pas de nouveau backtest ni preuve de gain.
