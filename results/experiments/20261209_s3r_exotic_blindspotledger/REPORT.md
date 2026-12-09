# H1-763 · BLINDSPOTLEDGER — la diversité existe, mais on ne sait pas l'exploiter

Onze grammaires, fixées avant audit, sur les mêmes 43 800 origines. Les six récentes corrigent **925 erreurs** dont aucune des cinq précédentes ne venait à bout, soit **5,72 % des 16 176 angles morts précédents**. L'innovation de grammaire H1-752 apporte 661 de ces corrections et **601 exclusives**, bien qu'elle soit moins bonne seule que CUT. Les 925 corrections nouvelles sont réparties sur les cinq années, 171 à 206 par an ; aucune de ces statistiques ne donne un moyen de les reconnaître en temps réel.

| Combinatoire | Exactitude équilibrée |
|---|---:|
| CUT | 55,714 % |
| Majorité de onze décisions | 55,729 % |
| Unanimité, repli CUT | 55,714 % |
| Moyenne des onze probabilités | 55,600 % |
| Borne a posteriori avec les réponses, cinq alternatives + CUT | 63,069 % |
| Borne a posteriori avec les réponses, onze alternatives + CUT | 65,178 % |

La moyenne de probabilités baisse le Brier de 0,245642 à 0,245570 mais change 1 021 décisions, pour **−0,115 point** de BA (IC 95 % par mois **[−0,249 ; +0,017]**). Si l'on cherche un sélecteur causal, sa cible doit porter sur l'avantage comparatif entre les grammaires, pas sur leur score global ni leurs désaccords bruts. La grammaire H1-752 a de la complémentarité rétrospective, **pas** une preuve de compétence qui autoriserait à la promouvoir ou à apprendre le sélecteur sur ce lot.

Alignement vérifié, plafond H1-740 reproduit, sources gelées par empreinte, fixture et deux rejouements d'agrégat identiques (0,545 s au premier CPU). Aucun ajustement, aucune réserve lue ni prédiction individuelle publiée.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p exotic763/{a,b}
python -m research.token_grammar.blindspotledger_h1_763 exotic763/a/metrics.json
python -m research.token_grammar.blindspotledger_h1_763 exotic763/b/metrics.json
cmp exotic763/{a,b}/metrics.json
```
