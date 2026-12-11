# GRAM · Quand l’écart de contrat est borné, seules certaines frontières sont certaines

Si le ratio joint vaut `G` et le rapport nouveau/ancien est garanti entre `L` et `U`, le ratio de l’ancien contrat appartient à `[G/U, G/L]`. Pour couper à ±2 %, on compare les deux extrémités. Avec des facteurs positifs, le ratio varie dans un seul sens : les extrêmes suffisent. En l’absence de borne vérifiée, retourner « inconnu ».

| Bande d’écart supposée | Cas ambigus sur 17 | Frontières du témoin non garanties | Premier + % / dernier − % certifié, sur la grille |
|---|---:|---:|---:|
| ±1 % | 4 | 3 | +4 / −3 |
| ±2 % | 8 | 5 | +5 / −4 |
| ±4 % | 12 | 9 | +7 / −6 |

Calcul exact sur la grille, comparé à l’énumération des valeurs d’écart. Ce sont des garanties conditionnelles, **pas** des estimations pour l’or ni le Brent. Les [archives jointes](../20261211_world_gold_brent_spx_ohlc/REPORT.md) ne prouvent aucun de ces intervalles. Une source à échéances séparées avec horaires de disponibilité peut fournir les bornes ; ne pas en fabriquer à partir d’une série lissée après coup. [Protocole](PROTOCOL.md) · [Code](contract_roll_interval.cjs). Aucun fit ni score.
