# J+1 · Le volume relatif ne débloque pas les désaccords collectifs

[Protocole gelé](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Préenregistrement `d1e1b1538f318a0a6ffdc75533332458b2c8cc74` avant calcul. Les **270/270 BA parent** sont reproduites à 10⁻¹² près ; 30 bras nouveaux, 300 scores/rejeux. Deux exécutions déterministes identiques (8.885 et 8.839 s), 26 825 fixtures parent, 19 683 nouvelles grilles de rang, 116 préfixes des caractéristiques et 420 contrôles préfixes du filtre (varient selon longueur des fenêtres). Aucun prix ou vecteur de prédictions publié.

| MONITOR | LAST | COUNT8 | Opposition seule | Volume seul | Opposition + volume | Volume retardé de 7 | CAL réponses décalées de 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 55,274 | 53,451 | 45,038 | 50,939 | 51,219 | 47,794 |
| 2016 | 46,932 | 54,954 | 54,038 | 50,897 | 50,632 | 54,038 | 52,555 |
| 2017 | 53,403 | 49,180 | 45,781 | 51,037 | 49,469 | 43,296 | 49,320 |
| 2018 | 55,632 | 51,347 | 45,797 | 44,368 | 49,596 | 50,425 | 52,027 |
| 2019 | 48,995 | 50,239 | 50,739 | 49,495 | 51,672 | 52,852 | 49,061 |
| 2020–21 | 57,362 | 52,992 | 49,735 | 53,859 | 51,509 | 50,979 | 47,998 |

### Dernière fenêtre, 731 jours (333 non-hausses, 398 hausses)

| Sélecteur | BA (%) | Borne absolue (%) | Borne du gain vs LAST (pp) | R/D classe 0 | R/D classe 1 | Origines hors support |
|---|---:|---:|---:|---:|---:|---:|
| COUNT-BIN | 49,735 | 47,387 | -11,669 | 65/84 | 72/110 | 0 |
| VOLUME-ONLY | 53,859 | 50,880 | -7,523 | 46/71 | 65/63 | 0 |
| COUNT-VOLUME | 51,509 | 48,461 | -10,641 | 58/102 | 95/89 | 0 |
| COUNT-VOLUME-LAG7 | 50,979 | 48,214 | -10,349 | 59/58 | 54/106 | 0 |
| COUNT-VOLUME-SHIFT7 | 47,998 | 45,358 | -14,345 | 103/116 | 109/168 | 0 |

Le volume seul améliore le mauvais filtre de compte (+4,124 pp nominaux, borne appariée +0,429 pp), mais reste inférieur au LAST sur la même fenêtre. L'ajout explicite volume + opposition produit 153 réparations et 191 dommages. Il ne bat pas le volume seul (borne −4,520 pp), le compte seul (−1,025 pp), le décalage temporel (−2,660 pp) ni les réponses CAL décalées (−0,490 pp). Malgré zéro origine récente hors support avec les seuils retenus, la sélection entre têtes reste nuisible. Le contrôle 2019 ne se transporte pas davantage. La granularité de trois niveaux du rang est définie avant le calcul ; ne pas chercher à la retuner sur MONITOR.

7/30 bornes positives contre LAST, 0/30 contre LAST et COUNT, 0/30 BA nominales ≥60 %, 0/30 bornes absolues ≥60 %. Aucun gain robuste ni promotion. Réserve 2022–2026 fermée. Il s'agit de prévisions historiques de direction, sans considération de PnL ni d'ordre.

Reproduction : `node run.js <CSV épinglé tronqué à 3654 lignes>`. Les résultats publics comprennent uniquement des agrégats.
