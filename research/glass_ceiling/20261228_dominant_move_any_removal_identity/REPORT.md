# Retrait de toute lettre vs dominant global — identité de frontière

**Résultat synthétique : MAX est strictement inclus dans ANY.** 390625 mots et 3 125 000 préfixes, JS 4036 ms. [Protocole](PROTOCOL.md) gelé dans `d45ed11b9a2409a32eb2ef93c7ca058d08e5850c`, [code](run.js), [agrégats](metrics.json).

Si S>0, une suppression retourne strictement le signe iff x>S ; si S<0, iff x<S ; si S=0 aucune. Il suffit de garder P=max(0,lettres) et N=min(0,lettres). MAX ou LAST implique ANY, mais le dominant absolu peut être du signe opposé à S. Contre-exemple trouvé [2,−1,−2] : S=−1, dominant choisi +2, MAX ne déclenche pas. Supprimer −2 donne +1, donc ANY déclenche. Même sans égalité de modules, [2,2,−3] donne S=1, retirer +2 retourne le signe, retirer −3 ne le fait pas.

| Règle | Mots avec au moins un préfixe déclenché (plafond inclus) | Première clôture au plafond8 |
|---|---:|---:|
| MAX | 216820 | 187215 |
| ANY | 235538 | 169735 |
| LAST | 109630 | 289795 |

ANY déclenche au moins une fois sans MAX dans 18718 mots, jamais l'inverse. Première clôture stricte plus tôt dans 23830 mots, jamais plus tard. Il existe 142536 préfixes ANY mais pas MAX, tous avec dominant absolu opposé au signe de S dans cette énumération. La clé `anyBeforeMax` du compteur JSON est un champ inutilisé, ne pas l'interpréter; les comparaisons correctes sont `anyEarlier`, `maxEarlier`. Aucun prix lu, ces fréquences concernent uniquement l'alphabet uniforme synthétique. Le premier passage est relatif au début commun, pas une domination du nombre total de segments après réinitialisations. Le test empirique MAX reste inchangé; ANY serait une nouvelle grammaire, pas correction rétrospective. Aucune réserve ni nouveau backtest.
