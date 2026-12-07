# D1-282 PATHAMBIG — deux trajectoires supposées, aucune information supplémentaire

[Protocole](../../../research/s3r_d1/PROTOCOL_282_PATHAMBIG.md) · [Code](../../../research/token_grammar/pathambig_d1.py) · [Mesures](metrics.json)

Si R=H−L et b=C−O, les variations des chemins O→H→L→C et O→L→H→C valent respectivement 2R+b et 2R−b. Ce sont donc deux transformations du corps/amplitude, pas des observations de l’ordre des transactions. Elles ne bornent pas la variation vraie en haut : une bougie de même OHLC peut faire plusieurs allers-retours entre les extrêmes.

Vérifié sur 43 800 barres en 1 825 fenêtres de 24 H1, erreur max après agrégation < 9×10⁻¹⁶, deux relectures identiques. Une transformation pourrait changer un ajustement, mais ne renforcerait pas l’information sur l’ordre, et ne justifie pas un fit dans cet audit. Aucun label, modèle, score ou accès à la réserve. Rejouer : `PYTHONPATH="$PWD/deps:$PWD" python -m research.token_grammar.pathambig_d1 --out out/d1-282`.
