# D1-419 PAYHOURS — un salaire horaire en hausse peut masquer une semaine en baisse

Cinq communiqués BLS de décembre, activité de novembre 2017–21, ont tous un embargo imprimé à **13 h 30 UTC**. Périmètre constant : ensemble des salariés du privé non agricole, hors séries distinctes pour le secteur manufacturier ou les salariés hors encadrement. Le produit salaire horaire × durée donne une approximation du salaire hebdomadaire moyen par salarié, pas la masse salariale agrégée ni un revenu corrigé de l'inflation. Variations calculées à partir des chiffres arrondis du communiqué et du précédent implicite de **la même édition**.

| Communiqué | Salaire horaire | Durée hebdo | Produit hebdo |
|---|---:|---:|---:|
| [Déc. 2017](https://www.bls.gov/news.release/archives/empsit_12082017.htm) | +0,189 % | +0,291 % | +0,480 % |
| [Déc. 2018](https://www.bls.gov/news.release/archives/empsit_12072018.htm) | +0,220 % | −0,290 % | **−0,071 %** |
| [Déc. 2019](https://www.bls.gov/news.release/archives/empsit_12062019.htm) | +0,248 % | 0 % | +0,248 % |
| [Déc. 2020](https://www.bls.gov/news.release/archives/empsit_12042020.htm) | +0,305 % | 0 % | +0,305 % |
| [Déc. 2021](https://www.bls.gov/news.release/archives/empsit_12032021.htm) | +0,258 % | +0,288 % | +0,547 % |

En 2018 les deux indicateurs ne racontent pas la même chose. L’archive de 2019 signale une republication le 21 février 2020 concernant le tableau A-5, et précise que le texte était inchangé. Cela documente la portée déclarée de la correction et ne certifie pas l'heure de diffusion effective d'un fichier particulier. Échantillon de cinq communiqués, aucune jointure BTC, aucun modèle, réserve fermée.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/payhours_d1.py). Le test initial a repéré une ponctuation confondue avec un décimal ; motif corrigé avant lecture du lot et deux agrégats identiques à l'octet.

```sh
python research/token_grammar/payhours_d1.py daily419/a
```
