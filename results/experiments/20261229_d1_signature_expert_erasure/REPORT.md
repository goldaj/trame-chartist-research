# J+1 — Le consensus après effacement d'expert retire les occasions, sans transport

[Protocole avant score](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 66 scores exploratoires (30 replays des cinq bras du routeur précédent, 36 nouveaux), 12 oracles diagnostiques. 4 410 fixtures dont 768 effacements et 116 contrôles de préfixe, deux exécutions identiques (13,925 et 13,031 s). Une clé projetée conserve les six autres bits ; chaque expert non-LAST est effacé tour à tour. Même support, mêmes seuils CAL, aucun réajustement TEST.

| Fenêtre | LAST | EXACT | COARSE | ANY | ALL | MAJ | ROT-MAJ | Oracle MAJ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 50,404 | 46,233 | 50,436 | 50,404 | 50,404 | 47,315 | 57,053 |
| 2016 | 46,932 | 48,901 | 51,877 | 48,434 | 48,901 | 48,901 | 47,436 | 53,663 |
| 2017 | 53,403 | 53,403 | 49,010 | 53,403 | 53,403 | 53,403 | 53,403 | 53,403 |
| 2018 | 55,632 | 55,632 | 52,658 | 54,914 | 55,632 | 55,632 | 55,632 | 55,632 |
| 2019 | 48,995 | 51,022 | 49,884 | 52,066 | 48,995 | 51,769 | 49,243 | 55,492 |
| 2020–21 | 57,362 | 57,362 | 57,362 | 57,362 | 57,362 | 57,362 | 57,362 | 57,362 |

En 2015–18, ALL et MAJ reproduisent **exactement les décisions EXACT** (zéro bascule contre ce bras). 2019 : 101/365 origines ont au moins une projection qualifiée, aucune les six ; 37 ont ≥4. MAJ 51,769 % vs LAST 48,995 % (23 réparations, 14 dégradations ; borne appariée +0,089 pp), mais vs EXACT 51,022 % borne −1,150 pp et vs COARSE −2,465 pp ; vs ROT-MAJ borne +0,852 pp, budgets de bascules différents (37/30). ALL efface les 13 décisions EXACT, sans signal. ANY 52,066 % mais borne −1,789 pp vs LAST. 2020/21 : aucune projection qualifiée dans les six effacements, ni exacte, ni rotation ; tous les bras 57,362 %, aucune bascule. L'oracle de la majorité ne franchit 60 % dans aucune fenêtre. Ce consensus structurel ne fournit pas de gain indépendant : experts dépendants de la même source, sélection des identités et des supports CAL, et disparition hors époque. Pas de retune, ni promotion, ni nouveaux prix, aucune réserve.

`node run.js <CSV strictement borné aux lignes 1–3654>` ; vérification FNV dans le script. TWIN gelé descriptif (vecteurs non rejoués).
