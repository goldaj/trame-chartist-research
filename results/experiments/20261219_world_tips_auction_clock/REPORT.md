# TIPS 10 ans : qualifier séparément adjudication et publication
[Protocole](PROTOCOL.md). Les deux archives portent le CUSIP 91282CCM1 et la même échéance 15 juillet 2031. Novembre rouvre le titre émis en juillet et ne représente plus dix ans entiers. Le taux retenu est le rendement réel à l’adjudication, pas la série secondaire à maturité constante.

| Adjudication | Avis et résultat TreasuryDirect | Clôture compétitive UTC | Rendement réel retenu | Demande/offre officielle | Règlement |
|---|---|---:|---:|---:|---|
| 22 juillet 2021 | [Avis](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/A_20210715_3.pdf) · [Résultat](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20210722_3.pdf) | 17 h | −1,016 % | 2,50 | 30 juillet |
| 18 novembre 2021 | [Avis](https://treasurydirect.gov/instit/annceresult/press/preanre/2021/A_20211110_4.pdf#page=1) · [Résultat](https://treasurydirect.gov/instit/annceresult/press/preanre/2021/R_20211118_3.pdf#page=1) | 18 h | −1,145 % | 2,43 | 30 novembre |

- Les avis disent 13 h New York ; convertir avec `Intl.DateTimeFormat("en-US",{timeZone:"America/New_York",hour:"numeric",minute:"2-digit",hourCycle:"h23"})`. Une heure fixe de 17 h UTC introduit une heure d'avance en novembre. L’horodatage au début de la date UTC fuit de 17 h ou 18 h avant la clôture. La date de règlement ajoute 8 ou 12 jours civils, sans correspondre à la publication.
- Les PDF de résultats indiquent le jour mais pas une heure précise de diffusion. La clôture est une borne d'antériorité pour le résultat compétitif. N'activer le signal H+1 qu'avec un reçu ou un historique officiel horodaté ; conserver la valeur absente sur la fenêtre dans ce pilote. Aucun écart au rendement avant adjudication calculé (ni cotation *when-issued*, ni consensus).
- Contrôle de provenance : le ratio officiel se calcule sur les sous-totaux **hors SOMA**. En novembre, ajouter les achats du compte de la Fed dans les deux sommes donne **2,32 au lieu de 2,43** ; en juillet les deux calculs donnent 2,50. Reproduction : diviser la colonne des offres reçues par celle des offres acceptées dans la ligne « subtotal », arrondir à deux décimales, puis refaire avec la ligne « total ». Cela isole une définition, pas un effet marché.

Aucun modèle, aucun score, aucune lecture de données réservées.
