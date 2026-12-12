# Adjudications : un mauvais dénominateur inverse deux signaux sur deux

[Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](METRICS.json). Les trois communiqués partagent CUSIP 91282CBL4 et échéance 15 février 2031. Les réouvertures ne sont pas des doublons : leurs deux dates et leurs résultats sont distincts. Les trois catégories de montants acceptés réconcilient exactement le total compétitif à chaque fois.

| Communiqué officiel | Part indirecte parmi les adjudications compétitives | Part indirecte si on inclut le total avec SOMA | Émission après |
|---|---:|---:|---:|
| [10 février](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20210210_3.pdf) | 60,61 % | 44,45 % | 6 j |
| [10 mars](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20210310_2.pdf) | 56,81 % | 53,45 % | 5 j |
| [12 avril](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20210412_4.pdf) | 59,60 % | 51,65 % | 3 j |

Le signe successif est **baisse puis hausse** avec le dénominateur compétitif, **hausse puis baisse** avec le total. La seconde fraction répond à une autre question ; ne pas l’étiqueter « part indirecte compétitive ». Les acheteurs indirects ne sont pas synonymes d’acheteurs étrangers. Clé recommandée : identifiant du titre **et date du communiqué**. L’émission ne prouve pas l’heure effective de publication ni la disponibilité intrahoraire.

Rejeu : fournir à `node check.mjs` le JSON des trois lignes relevées dans ces PDF (champs `release,issue,dealer,direct,indirect,competitive,total`, montants acceptés seulement). Aucun montant brut publié ici, aucun ajustement sur BTC, frais, ordre ou réserve.
