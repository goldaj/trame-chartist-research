# Rangs conditionnels des pairs : pas de transfert du signal

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

Les trois pairs votent selon le rang de leur amplitude dans leurs propres lettres antérieures ; les contrôles tournent les appartenances par signe, sans changer l'amplitude ni la taille du groupe. Aucun groupe inconnu en DEV. Les comptes des signatures courantes sont conservés dans le token. Même support pour tous les bras, pas de réajustement.

| Bras | BTC 2019 | BTC 2020/21 | ETH 2020/21 | XRP 2019 | XRP 2020/21 | LTC 2020/21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 51,005 | 57,362 | 55,271 | 58,100 | 56,684 | 53,245 |
| COUNT | 51,968 | 59,011 | 55,506 | 56,689 | 57,029 | 51,533 |
| ALL | 50,974 | 55,073 | 54,442 | 59,306 | 54,583 | 50,965 |
| SAME | 53,582 | 55,585 | 54,359 | 53,167 | 53,979 | 51,858 |
| OPP | 46,768 | 56,265 | 54,705 | 60,083 | 56,471 | 51,783 |
| ROT-SAME | 53,632 | 56,247 | 50,491 | 53,688 | 53,868 | 49,970 |
| ROT-OPP | 51,869 | 56,467 | 57,910 | 55,151 | 52,638 | 50,970 |
| LAG-SAME | 50,509 | 54,503 | 51,512 | 49,593 | 55,151 | 51,777 |
| GROUP | 51,453 | 56,694 | 53,435 | 51,078 | 57,659 | 50,734 |
| CONTRAST | 50,006 | 56,642 | 52,924 | 57,044 | 54,519 | 52,462 |

BTC récent : SAME vote différent d'ALL sur 237/731 origines, de ROT-SAME sur 307, OPP de sa rotation sur 310. GROUP simple (56,694 %) est meilleur parmi les bras enrichis ; COUNT 59,011 %, GROUP −20 bonnes nettes, borne −4,237 pp. OPP 56,265 % (−16 nettes), rotation OPP 56,467 % rivalise. **XRP OPP atteint 60,083 % en 2019**, +10 bonnes nettes contre COUNT 56,689 % mais borne −1,108 pp ; en 2020/21 56,471 % contre COUNT 57,029 %, −3 nettes. ETH ROT-OPP est le meilleur enrichi récent (57,910 %, +14 nettes contre COUNT, borne −0,586 pp), pas le signal correctement apparié. LTC CONTRAST 2019 56,509 % puis 52,462 % contre LAST 53,245 %. Aucun signe de transfert robuste ; aucun 60 % confirmé.

80 évaluations, 4 096 fixtures, mêmes données natives historiques, 16 empreintes validées, deux exécutions identiques. Les cibles sont corrélées ; aucun nouveau téléchargement ni réserve 2022–26, aucun prix/vecteur individuel. Témoins non appariés à TWIN, pas de promotion ou retuning.
