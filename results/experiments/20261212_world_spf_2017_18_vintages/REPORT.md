# SPF 2017–18 : huit éditions d'origine, CPI et PCE non interchangeables

[Protocole](PROTOCOL.md) · [Code](check.py). Médianes d'inflation annuelle moyenne sur 10 années **civiles** depuis la première publication. Dates contrôlées contre les PDF et le [calendrier de la Fed de Philadelphie](https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/survey-of-professional-forecasters/spf-release-dates.txt) (SHA256 `b5dd7c4c4b9114e455c3cce4aa55f6d90283e10b6fd34d781e46f2533812f390`).

| Publication | Dépôt → diffusion | CPI10 / PCE10 | Signes des révisions à fenêtre fixe |
|---|---:|---:|---|
| [2017 Q1 · 10 février](https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/survey-of-professional-forecasters/2017/spfq117.pdf?la=en) | 3 j | 2,30 / 2,10 % | nouvelle fenêtre |
| [2017 Q2 · 12 mai](https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/survey-of-professional-forecasters/2017/spfq217.pdf?la=en) | 3 j | 2,30 / 2,09 % | stable / baisse |
| [2017 Q3 · 11 août](https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/survey-of-professional-forecasters/2017/spfq317.pdf?la=en) | 3 j | 2,25 / 2,00 % | baisse / baisse |
| [2017 Q4 · 13 novembre](https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/survey-of-professional-forecasters/2017/spfq417.pdf?la=en) | 6 j | 2,20 / 2,00 % | baisse / stable |
| [2018 Q1 · 9 février](https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/survey-of-professional-forecasters/2018/spfq118.pdf?la=en) | 3 j | 2,25 / 2,00 % | nouvelle fenêtre |
| [2018 Q2 · 11 mai](https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/survey-of-professional-forecasters/2018/spfq218.pdf?la=en) | 3 j | 2,30 / 2,00 % | hausse / stable |
| [2018 Q3 · 10 août](https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/survey-of-professional-forecasters/2018/spfq318.pdf?la=en) | 3 j | 2,20 / 2,00 % | baisse / stable |
| [2018 Q4 · 13 novembre](https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/survey-of-professional-forecasters/2018/spfq418.pdf?la=en) | 7 j | 2,21 / 2,01 % | hausse / hausse |

Les six valeurs antérieures comparables reprennent bien le chiffre de l'édition précédente. **4/6** transitions diffèrent de catégorie de signe entre CPI et PCE (stabilité vs mouvement, jamais opposition stricte). L'édition 2018 Q1 affiche séparément **2017–2026** en ancien bloc et **2018–2027** en nouveau ; la hausse 2,20→2,25 % ne doit pas compter comme révision de la même fenêtre. La date de remise anticiperait la disponibilité publique de **31 jours cumulés** sur huit éditions ; admission prudente au lendemain UTC de la diffusion, faute d'heure certifiée. Les lignes calendaires écourtées doivent être liées à une année validée sur les deux dates, sinon une note de bas de page peut faire rattacher un trimestre à la mauvaise année.

Nommer les PDF `AAAA-Q.pdf` et leurs extractions `AAAA-Q.txt` via `pdftotext -layout`, puis `python check.py DOSSIER` imprime les huit empreintes et les chiffres d'époque. Ces huit événements sont insuffisants pour un verdict prédictif ; le taux réel TIPS reste une autre source. Aucun prix, aucun fit, aucun score ni donnée BTC réservée.