# Auto-bords asynchrones des pairs : pas d'avantage robuste face aux comptes

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

Chaque pair émet ses propres fragments d'autorépétition et garde le signe net du dernier mot clos. Les signes sont additionnés, joints au signe cible et compte courant. Horloges miroir, antipode, fixe, et calendrier retardé à durée identique avec contenu frais ; le décalage TOKEN-LAG réutilise le contenu ancien. Aucun réajustement après résultat.

| Bras | BTC 2019 | BTC 2020/21 | ETH 2020/21 | XRP 2020/21 | LTC 2020/21 |
|---|---:|---:|---:|---:|---:|
| LAST | 51,005 | 57,362 | 55,271 | 56,684 | 53,245 |
| COUNT | 51,968 | 59,011 | 55,506 | 57,029 | 51,533 |
| BORDER | 51,373 | 51,264 | 53,612 | 54,174 | 54,705 |
| MIRROR | 48,129 | 55,763 | 55,244 | 54,127 | 52,819 |
| ANTI | 50,690 | 49,934 | 52,838 | 51,987 | 52,974 |
| FIX4 | 54,679 | 50,777 | 57,068 | 55,731 | 51,383 |
| CLOCK-LAG | 51,174 | 53,231 | 55,258 | 54,809 | 52,816 |
| TOKEN-LAG | 48,298 | 57,659 | 54,994 | 55,400 | 52,046 |
| FRESH | 49,145 | 53,762 | 56,101 | 56,996 | 51,555 |
| LAG-FRESH | 51,504 | 52,404 | 55,934 | 54,901 | 51,571 |

BTC récent : 365 fermetures BORDER (279 déclenchements) sur trois pairs, 363/288 MIRROR, 362/279 ANTI, 546 FIX4. CLOCK-LAG reprend 365 fermetures sur le lot, les durées sont exactes sur toute la série. Vote BORDER différent de CLOCK-LAG sur 466/731 jours. BORDER 51,264 % contre COUNT 59,011 %, soit −56 réponses nettes, borne −11,855 pp ; CLOCK-LAG 53,231 % et TOKEN-LAG 57,659 % sont meilleurs descriptivement, non validés. En LTC seul, BORDER atteint 54,705 % contre COUNT 51,533 %, +29 réponses nettes, borne +0,430 pp, mais face au meilleur témoin LAST 53,245 % la borne est −1,490 pp ; 2019 ne se transporte pas (50,781 % vs 53,724 %). ETH FIX4 57,068 % vs COUNT 55,506 %, +15 nettes, borne −1,160 pp. Aucun avantage confirmé.

4 actifs × 2 fenêtres × 10 bras = 80 évaluations, 32 805 exécutions synthétiques de parseur, 262 440 contrôles de préfixe, correspondance des durées vérifiée sur chaque pair. Deux sorties identiques. Les 16 empreintes des archives natives pré-2022 sont vérifiées ; aucun prix ou prévision individuelle publié, aucune réserve. Témoins locaux non appariés à TWIN. Ne pas retuner.
