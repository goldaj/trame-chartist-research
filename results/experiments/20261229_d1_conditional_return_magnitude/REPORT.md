# J+1 · Amplitude moyenne conditionnée par le signe

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 222/222 scores BA du parent reproduits à 10⁻¹² près, 42 nouveaux, 27 082 fixtures et 116 préfixes causaux, deux replays identiques 7.581/7.707 s. Les classes sans observation ont un code distinct, jamais d'abstention. Les moyennes/médianes portent sur les amplitudes des rendements simples des huit jours clôturés par signe ; les témoins gardent ces signes, rotation des amplitudes ou retard sept jours. MAG-COUNT est le compte discrétisé en dessous/égalité/au-dessus de 4, avec dernier signe. SUM-MAG utilise le signe de la somme des rendements simples, pas un rendement composé. Lissage/train et bootstrap identiques au parent. Réserve fermée.

| Fenêtre | LAST | MEAN-MAG | MED-MAG | MEAN-COUNT | ROT | LAG7 | SUM | MAG-COUNT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 47,662 | 54,578 | 52,317 | 45,700 | 43,913 | 48,128 | 54,763 |
| 2016 | 46,932 | 46,419 | 47,811 | 49,863 | 50,302 | 47,811 | 47,811 | 51,749 |
| 2017 | 53,403 | 49,931 | 52,082 | 52,513 | 54,630 | 50,223 | 47,890 | 52,914 |
| 2018 | 55,632 | 53,481 | 53,739 | 53,819 | 51,742 | 53,169 | 53,954 | 51,641 |
| 2019 | 48,995 | 54,978 | 55,044 | 53,001 | 52,168 | 54,575 | 49,228 | 52,466 |
| 2020–21 | 57,362 | 54,566 | 49,848 | 52,297 | 50,887 | 50,620 | 53,151 | 49,618 |

**Lecture récente.** 440/731 codes moyenne réelle différents de la rotation, 375 du retard, 104 de la médiane. Quatre origines avec classe absente ; sept vecteurs distincts parmi sept bras, donc les codes ont un effet réel. MEAN-MAG 54,566 % contre LAST 57,362 % (0R114D / 114R0D en classe 0/1, borne delta -5,951 pt), borne absolue 52,184 %. L'ordre réel est devant certains contrôles en valeur ponctuelle mais ses bornes contre rotation (-0,429) et retard (-0,043) restent négatives. La médiane s'effondre à 49,848 %, la fréquence jointe à 52,297 %. 2015 médiane 54,578 %, positive contre LAST mais sous COUNT en borne ; 2019 moyenne 54,978 %, borne LAST presque nulle, négative contre COUNT/rotation/retard. 10/42 bornes positives LAST, 0/42 contre LAST et COUNT, 0/42 BA nominales ≥60 %. Aucune preuve de transport. Ne pas retoucher les seuils ni qualifier le contraste de signature prédictive ; cette expérience ne fournit pas un nouveau sélecteur. Aucun prix individuel, prévision par date ou poids publié.

**Attribution des décisions.** Les 440 différences ci-dessus sont des codes moyenne/rotation, pas des changements de décision face à LAST. Le vrai bras change 228/731 décisions face à LAST, toutes de non-hausse vers hausse (114 réparations en classe 1 et 114 dommages en classe 0). L'exactitude brute reste 416/731, soit 56,908 %, mais le rappel de classe 0 tombe de 208/333 (62,462 %) à 94/333 (28,228 %), d'où la BA 54,566 % au lieu de 57,362 %. Il s'agit d'une attribution arithmétique sur agrégats déjà publiés, sans nouveau test. Ne pas confondre token changé, décision changée et correction utile.
