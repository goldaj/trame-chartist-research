# WORLD — Les XML d’adjudication donnent la minute de diffusion déclarée

Prolongement du [premier audit des PDF](../20261215_world_treasury_auction_clock_pilot/REPORT.md), qui n’avait pas trouvé l’heure de diffusion publique dans le texte des avis. Les fichiers XML du Trésor exposent deux champs distincts : clôture de l’adjudication à 13:00 et `ReleaseTime` une ou deux minutes après.

| Résultat compétitif | `ReleaseTime` XML | Génération PDF, heure de New York | Minute déclarée convertie en UTC |
|---|---:|---:|---:|
| [10 mars 2021](https://www.treasurydirect.gov/xml/R_20210310_2.xml) | 13:01 | 13:01:59 UTC−05 | 18:01 |
| [12 mai 2021](https://www.treasurydirect.gov/xml/R_20210512_2.xml) | 13:01 | 13:01:54 UTC−04 | 17:01 |
| [9 novembre 2021](https://www.treasurydirect.gov/xml/R_20211109_1.xml) | 13:02 | 13:02:13 UTC−05 | 18:02 |

La conversion suppose que le champ XML, qui n'indique pas de fuseau dans ces fichiers, suit le même fuseau que la clôture explicitée dans l’avis d’offre. Ce choix est cohérent avec les trois PDF qui contiennent le décalage. La chronologie du Trésor [définit son instant officiel de diffusion](https://www.treasurydirect.gov/research-center/timeline/auctions/) par la livraison du fichier de résultats à son serveur de distribution dans le processus documenté. **Cette horloge d’émetteur n’est pas une preuve de l’heure de réception de chaque abonné.** Les en-têtes HTTP `Last-Modified` de tous les exemplaires consultés sont en mai 2026 et ne doivent pas fournir le temps du signal.

**Garde pour un pilote H+1 :** la prévision émise à l’heure de clôture compétitive ne voit pas le résultat ; utiliser au plus tôt la prochaine origine horaire UTC après la minute déclarée, avec un test de retard additionnel. Garder les surprises de rendement hors du modèle sans référence *when-issued* antérieure et comparable. Étendre l’archive des XML avant d’ajuster quoi que ce soit : trois événements suffisent pour vérifier le mécanisme de l’horloge, pas pour évaluer un signal. [Protocole](PROTOCOL.md) · [Code](check.py) · [Empreintes et lecture des champs](metrics.json).
