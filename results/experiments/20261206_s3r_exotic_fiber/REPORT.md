# Cycle 45 · FIBER : comprimer un token par familles

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/31800046c4051fbc5774f1fc60896f9b96790d53/research/s3r_exotic/PROTOCOL_45_FIBER.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Compression des 128 champs ENAMEL en 32 composantes à partir des seules données d'apprentissage. Le groupement sémantique préserve quatre composantes par famille. Deux témoins font entrer les mêmes champs, soit avec une ACP globale soit en permutant les groupes avant de compresser.

| Année | Ancre | PIVOT | Brut 128 | Brut 8 | FIBER | Groupes permutés | ACP globale |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,47 % | 53,47 % | 53,44 % | 53,81 % | 53,18 % |
| 2018 | 56,66 % | 57,23 % | 56,68 % | 57,29 % | 56,43 % | 56,25 % | 56,65 % |
| 2019 | 55,60 % | 57,19 % | 56,96 % | 56,98 % | 57,11 % | 57,15 % | 57,03 % |
| 2020 | 56,00 % | 56,58 % | 56,24 % | 56,58 % | 56,65 % | 56,68 % | 56,51 % |
| 2021 | 53,63 % | 53,55 % | 53,22 % | 53,42 % | 53,16 % | 53,66 % | 52,73 % |
| Regroupé | 55,01 % | 55,54 % | 55,24 % | 55,48 % | 55,28 % | 55,43 % | 55,14 % |

**Résultat négatif.** La compression sémantique fait +0,04 pp face au token brut de 128 champs, mais −0,15 pp face à un regroupement permuté et −0,20 pp face au simple token à huit champs. Aucun des critères préenregistrés ne passe. Sur le TRAIN du pli 2021, FIBER conserve 84,22 % de la variance normalisée, face à 91,71 % pour l’ACP globale et 67,74 % pour les groupes permutés. Préserver la variation statistique des champs n'est pas nécessairement préserver ce qui prédit le prochain mouvement. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : familles et dimensions exactes, prédictions TRAIN et composantes invariantes sous intervention hors TRAIN, masque neutre, preuves de causalité ENAMEL, comparateurs inchangés strictement identiques, replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.fiber --out exotic45`. [Provenance, métriques et variance retenue](metrics.json), aucune réserve ouverte ni donnée par cas publiée.

**Suite :** privilégier les composantes qui prédisent la direction en apprenant une lecture supervisée, partiellement hors pli à l'intérieur de TRAIN, plutôt que de conserver uniquement la variance du token.
