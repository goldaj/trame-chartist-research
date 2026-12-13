# H+1 · Même continu, l’historique OKX démarrant en septembre 2021 ne suffit pas seul

La [page historique OKX](https://www.okx.com/historical-data) annonce des exécutions depuis septembre 2021 et un historique de funding depuis mars 2022. On ne suppose ni que le premier jour du contrat BTC choisi est déjà vérifié, ni que les fichiers ont une horloge de réception. On donne à OKX la **couverture la plus favorable** après deux heures de mise en route et on calcule le plafond sur les **43 800 origines** de CUT (55,714 %), en laissant toutes les autres décisions inchangées.

| Support | Heures | Erreurs CUT classe 0 / 1 | Plafond sans dégradations |
|---|---:|---:|---:|
| OKX supposé continu de septembre à décembre 2021 | 2 925 | 669 / 618 | 58,658 % |
| Premiers jours BitMEX juil.–déc. (témoin déjà calculé) | 144 | 35 / 37 | 55,879 % |
| Union dédupliquée | 2 974 | 690 / 625 | **58,723 %** |

Le témoin [BitMEX](../20261212_valid_bitmex_free_coverage_ceiling/REPORT.md) reproduit exactement 144 h et 72 erreurs ; 95 heures et 44 erreurs se chevauchent avec le scénario OKX. Pour 60 %, il manque encore **1,277 point équilibré**, même à pouvoir de sélection parfait sur les deux supports. Cela ne borne pas un modèle capable de généraliser hors dates d'observation ou une autre archive plus ancienne. Le funding officiel annoncé n’est pas étudié car son historique tombe dans la réserve. Conserver OKX comme source de falsification ou de transfert, pas comme unique canal de couverture de ce lot.

[Protocole](PROTOCOL.md) · [Code](coverage.py). Aucun téléchargement d'archive, aucune prédiction par cas, fit ou réserve. Deux sorties identiques.
