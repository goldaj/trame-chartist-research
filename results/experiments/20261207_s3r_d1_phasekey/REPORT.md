# D1-221 PHASEKEY : le témoin variable casse l’alias, CLOCKFACE ne bat pas TWIN

[Protocole](../../../research/s3r_d1/PROTOCOL_221_PHASEKEY.md), gelé à `27bbc046967e8bdc5ae5b676fde1974ec6d8b4f9`. Le déphasage du jour précédent est maintenant +5 h ou −5 h selon une clé calendaire déterministe indépendante du prix. La fixture confirme que les normes se conservent tandis que les produits entre exemples changent. Date de décision, horizon et vecteurs des autres bras sont identiques à D1-220.

| Bras | Direction équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| CLOCKFACE inchangé | 54,377 % | 0,247764 | 22 |
| Jour courant seul | 53,572 % | 0,248022 | 192 |
| Témoin à rotation variable | 53,775 % | 0,247779 | 42 |

Le nouveau témoin change 50 décisions par rapport à l'ancien (rotation constante, alias). Le bras principal garde +0,602 point descriptif sur le témoin corrigé mais IC95 % apparié [−0,082 ; +1,331], et reste à −0,144 point contre TWIN. Aucun gain ni validation indépendante. L'original reste intact.

`python -m research.s3r_d1.phasekey_d1_221 --out daily221` avec archive privée D1-220 et cache Bitstamp épinglés ; deux replays CPU identiques (métriques et prédictions privées). 1 826 jours 2017–21 ; aucune réserve ouverte ni donnée individuelle publiée.
