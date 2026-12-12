# Horloge TreasuryDirect : génération après clôture, publication non attestée

[Protocole](PROTOCOL.md) · [Code](check.py). Les deux noms XML existent dans l'[ancienne API](../20261212_d1_treasury_bidder_api_probe/REPORT.md), mais renvoient **404** dans le répertoire où les PDF sont effectivement accessibles. Cela ne démontre ni que les XML n'ont jamais existé ni qu'aucun autre répertoire n'est possible. Ne pas inventer le timestamp manquant. Diagnostic séparé : les PDF officiels [13 décembre](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20211213_1.pdf) et [20 décembre](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20211220_1.pdf) contiennent une date de création PDF.

| Édition | Clôture compétitive inscrite | Création PDF | Écart |
|---|---:|---:|---:|
| 13/12/2021 | 11 h 30 ET | 11 h 32 min 01 s ET | 2 min 01 s |
| 20/12/2021 | 11 h 30 ET | 11 h 32 min 21 s ET | 2 min 21 s |

Ces deux documents sont compatibles avec une génération peu après clôture, pas une preuve de l'instant de mise à disposition. Le `Last-Modified` HTTP date de mai 2026 pour les deux, sans rapport attesté avec la première mise en ligne. Pour rejouer une valeur dès l'après-midi, il manque une heure de réception contemporaine vérifiable. À défaut, conserver la garde au lendemain **00 h ET** après la date imprimée (05 h UTC ici), sans ouvrir la réserve. Aucun score.

Réexécution : `python check.py <cache> xml` puis `python check.py <cache> pdf` (Poppler `pdfinfo`). PDF SHA-256 : 13/12 `8feff4989c755fb157d8a210427083052a619be7ece7e320a1f784f8b807bfea` ; 20/12 `14aa6a036ba07714f4a89a9621cb4fd7490d23fc9062de9e730ad6b5c0dfdbdc`.
