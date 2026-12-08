# H1-694 BOJREALIZED — flux réalisés, stock et date d’application

[Protocole](PROTOCOL.md) gelé avant l’audit (47fe2a70233d9b7eed214fb9d4aae17e1a2c936d), suite de [H1-693](../20261208_s3r_exotic_asiapolicyetf/REPORT.md). La [Banque du Japon](https://www.boj.or.jp/en/statistics/boj/fm/ope/) indexe un [ZIP historique distinct des prêts et encours](https://www.boj.or.jp/en/statistics/boj/fm/ope/etf/pastetfreit.zip) de 388 KB. Le téléchargement local a expiré après 8 s, la consultation hébergée n’a pas rendu le ZIP. Aucun instant reconnu de première disponibilité d’une valeur quotidienne ; la [note sur les résultats quotidiens](https://www.boj.or.jp/en/statistics/outline/notice_2004/nton02.htm) ne donne pas une heure propre aux achats ETF pour ces jours. Ne pas prendre une date de transaction pour une date de publication.

| Mois observé | Montant vérifié | Statut |
|---|---:|---|
| Août 2018 | — | [rapport d’exercice](https://www.boj.or.jp/en/research/brp/mor/mor190719.htm) rétrospectif ; valeur mensuelle exacte non vérifiée. |
| Mars 2020 | 1 548,4 Md¥ | Achats, agrégés par date de transaction. |
| Avril 2020 | 1 227,2 Md¥ | Même mesure. |
| Mars 2021 | 35 900 Md¥ | **Encours en fin de mois**, pas les achats du mois. |

Les deux montants d’achats proviennent du [rapport publié le 9 septembre 2021](https://www.boj.or.jp/en/research/brp/mor/mor210909.htm), [table et texte, section ETF](https://www.boj.or.jp/en/research/brp/mor/data/mor210909.pdf#page=74). Avril est **20,74 % sous mars**, sans que cela soit une mesure de consommation du plafond d’encours annualisé. Le rapport sépare aussi achats ordinaires et programme spécifique dans son décompte d’opérations. Les chiffres rétrospectifs ne sont pas joints à leur mois observé.

La décision du 19 mars 2021 n’est pas le démarrage effectif : l’[annexe opérationnelle du 23 mars](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2021/rel210323d.pdf#page=1) désigne le **1ᵉʳ avril 2021**, 13 jours après la décision, pour les achats modifiés. Le token devrait distinguer « annoncé », « applicable » et « réalisé », avec trois preuves d’horloge distinctes. Ici : pas de série horaire qualifiée, donc **aucun backtest**. [Métriques](metrics.json), deux calculs identiques : `node research/token_grammar/bojrealized_h1.mjs`.
