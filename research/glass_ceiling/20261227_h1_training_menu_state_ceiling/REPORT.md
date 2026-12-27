# Plafond du menu TRAIN H+1 par mot observable

[Protocole](PROTOCOL.md) gelé au commit 45df4056f661e782e05e2b61ec2eb77f7b88a01f. 42/42 scores reproduits, 4000 placebos conditionnels, 16 SHA, fixtures PASS. Tous les choix oracle utilisent les labels TEST, non causaux.

| Fenêtre | Oracle origine | Oracle groupe LAST | Groupe BAG | Groupe WORD | WORD libre | Mots occupés |
|---|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 99.032 % | 55.059 % | 56.536 % | 65.076 % | 65.414 % | 255/256 |
| 2019NovDec | 98.895 % | 57.119 % | 58.776 % | 68.562 % | 68.912 % | 253/256 |

La quasi-perfection origine s'effondre à 65,076/68,562 % pour un choix statique par mot. Le gain WORD vs groupe LAST vaut +10,018 pp en août–septembre, inférieur aux médianes placebo (+11,319/+11,390), p .951/.962. En novembre–décembre +11,443 pp dépasse les 95e centiles +10,757/+10,897, p .008/.019. Ce dernier contraste est un indice exploratoire de structure conditionnelle au-delà de la capacité sous ces deux nulls, **pas de transport sur la première fenêtre** et pas preuve de dépendance prédictive exploitable. Les labels permutés/rotés à signe dernier fixé conservent le signal LAST mais pas toute dépendance commune ; pas de garantie d'échangeabilité. 255/253 mots occupés, 10/12 singletons. Les modèles WORD causalement entraînés perdent face à LAST sur les deux fenêtres ; ne pas choisir la fenêtre ni le menu ex post. [Métriques](metrics.json), [code](run.py), pas de réserve ni promotion.
