# Monde J+1 · Ancienneté du désaccord par pair

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Contrôle d'alias](alias_check.py). 520/520 BA parent reproduites exactement à 10⁻¹², 64 nouvelles (huit bras × huit fenêtres), 16 SHA, 344 fixtures supplémentaires et 188 préfixes causaux, deux replays natifs identiques 13,083/12,913 s (SHA `2f9165f6fd6a3adf6038e601299c5ee2da2f6d4f489f3104ff2b72409ac1e2ef`). Le champ technique disActive compte les codes DIS-RANK dont somme pondérée positive, **pas** le nombre de désaccords ; il n'entre dans aucune estimation. Réserve fermée.

| Actif / fenêtre | LAST | RES-RANK | Inverse | Rotation | Retard | DIS-RANK | DIS-ROT | DIS-LAG | DIS-MAX |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 52,865 | 53,131 | 50,938 | 49,890 | 51,651 | 52,216 | 48,843 | 51,005 |
| BTC 2020–21 | 57,362 | 58,628 | 58,428 | 57,702 | 57,497 | 57,365 | 57,439 | 55,441 | 57,362 |
| ETH 2019 | 56,510 | 53,699 | 54,571 | 56,530 | 54,864 | 52,652 | 51,897 | 53,120 | 53,632 |
| ETH 2020–21 | 55,271 | 56,458 | 55,975 | 55,216 | 56,197 | 57,356 | 56,983 | 55,837 | 55,614 |
| XRP 2019 | 58,100 | 56,697 | 56,440 | 56,478 | 56,629 | 56,267 | 57,557 | 55,920 | 56,923 |
| XRP 2020–21 | 56,684 | 55,716 | 54,991 | 54,947 | 54,236 | 55,998 | 55,600 | 53,211 | 55,489 |
| LTC 2019 | 53,709 | 53,904 | 54,189 | 53,671 | 55,060 | 54,557 | 55,413 | 52,928 | 54,557 |
| LTC 2020–21 | 53,245 | 54,232 | 54,216 | 51,792 | 52,582 | 51,372 | 50,944 | 52,703 | 51,372 |

**BTC récent.** RES-RANK 58,628 % vs LAST 57,362 % (26R0D / 0R21D en classe 0/1), borne LAST -0,078 pt ; COUNT -0,608, BODY -2,165, VOL -1,004, rotation -0,902, retard -0,978. Inverse 58,428 %. Les codes inverses/rotation/retard diffèrent sur 186/184/159 des 731 jours, huit vecteurs distincts parmi huit bras. LTC RES-RANK 54,232 % devance COUNT et VOL en borne, mais non LAST, BODY ou retard ; 2019 sans transport. 1/64 bornes positives LAST, 0/64 positives LAST+COUNT, 0/64 nominales≥60 %.

**Alias exact découvert après calcul.** DIS-RANK est exactement le compte sur toutes les huit fenêtres (deltas nuls) malgré les durées variables. Explication : les pairs en désaccord ont des poids strictement plus élevés que les pairs d'accord dont le score est zéro ; tous appartiennent au même signe binaire. Les rangs à égalité conservent leur somme à l'intérieur du groupe. Pour trois pairs, avec c pairs haussiers, si LAST=0 la somme de leurs rangs vaut 0,6,10,12 pour c=0,1,2,3 ; si LAST=1, elle vaut 0,2,6,12. Conditionné au signe LAST, ce code est un renommage bijectif du compte, sans information d'ancienneté propre. 1 024 combinaisons synthétiques de durées 0..7 et dernier signe vérifiées après le test sans donnée ni ajustement supplémentaire. Les rotations et le retard brisent cet alias mais ne certifient pas un signal actuel. Le rang de résidence des deux états contient plus d'information, mais ne transporte pas un gain robuste. Ne pas retoucher DIS-RANK ou ses seuils : la durée s'annule dans ce codage ; chercher une représentation dont les valeurs ne se réduisent pas au groupe binaire. Aucun résultat financier ni validation indépendante.
