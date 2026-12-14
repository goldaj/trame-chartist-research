# Premier passage Bitfinex : les groupes liés ne changent pas le résultat sur ce lot

312 fenêtres vérifiées au point 414. **300 premiers passages atomiques à ±1 BTC**, tous certifiés aussi au niveau transactionnel (même milliseconde et même sens, quel que soit l’ordre interne). Un seul groupe mixte proche d’un seuil exige l’énumération dynamique ; aucun n’exige la borne pessimiste de grands paquets. Cela ne garantit pas une concordance sur de nouvelles fenêtres.

Le solde terminal émet **283** fois et son sens est opposé au premier passage dans **69 fenêtres** (27/17/25 sur 2019/2020/2021). Les deux représentations ne sont donc pas équivalentes, mais ces désaccords ne montrent pas laquelle prédit mieux. Ne pas traiter la milliseconde de transaction comme la disponibilité historique ; la marge de cinq minutes reste une hypothèse. Aucun label, aucun fit avant clôture et quotas, réserve fermée.

[Protocole](PROTOCOL.md) · [Code](valid_bitfinex_tied_first_passage.py) · [Mesures](metrics.json).