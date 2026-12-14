# Un surcroît de prudence réduit les faux changements, sans créer de gain J+1

Sur **178 jours** du second semestre 2021, 165 ont au moins un expert en désaccord. À chaque date, seules les cibles terminées depuis **strictement avant** cette date peuvent alimenter la mémoire. Les variantes regardent les mêmes décisions causales des experts.

| Règle | Dates prêtes | Précision sur les 178 dates | Réparées / ajoutées | Placebo médian |
|---|---:|---:|---:|---:|
| TWIN | — | 55,738 % | — | — |
| Moyenne, par signe de TWIN | 156 | 45,779 % | 21 / 38 | 51,403 % |
| Borne basse posterior, par signe | 156 | 55,157 % | 0 / 1 | 55,157 % |
| Moyenne, tous signes | 163 | 48,913 % | 23 / 35 | 51,163 % |
| Moyenne par signe retardée de 14 j | 158 | 50,897 % | 21 / 29 | 50,897 % |

La borne prudente réduit la décision à une seule bascule et ne corrige rien ; avoir 156 dates avec au moins cinq cas passés n’implique pas que la preuve suffise pour agir. Le candidat conditionné non prudent est sous 97,1 % des placebos (égaux ou meilleurs). Des dépendances en temps et le choix parmi plusieurs experts empêchent d’interpréter la borne posterior comme une garantie formelle ; c’est une règle de décision testée, non un test de validité par date.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). Rejeu : mêmes arguments que [la ventilation du menu J+1](../20261214_valid_d1_oracle_half_class/REPORT.md). Réserve fermée, pas de nouveau seuil sélectionné ni de prévision individuelle publiée.