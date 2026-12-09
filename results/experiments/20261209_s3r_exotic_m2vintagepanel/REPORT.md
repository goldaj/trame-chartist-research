# H1-908 · M2VINTAGEPANEL

> Addendum du 9 décembre : [D1-826](../20261209_s3r_d1_m2seamrepair/REPORT.md) vérifie que le format hebdomadaire du 11 février 2021 contenait déjà la mesure mensuelle de janvier. Le périmètre et les résultats de ce rapport restent ceux du panel initial.

**Onze éditions mensuelles d’origine de H.6 vérifiées, de février à décembre 2021.** Elles couvrent les mois mesurés janvier à novembre, avec le mois précédent et l’avant-dernier mois lus dans la même édition. Le calcul utilise les niveaux M2 désaisonnalisés, pas M1 ni une série révisée téléchargée aujourd’hui. [Archives et cadence de la Fed](https://www.federalreserve.gov/releases/h6/) · [fiche technique du passage à la publication mensuelle](https://www.federalreserve.gov/releases/h6/h6_technical_qa.htm).

Quatre éditions donnent une heure explicite dans l’en-tête, donc première origine admissible une heure plus tard : février et novembre **19 h UTC**, mars et août **18 h UTC**. Pour les sept autres, le test ne suppose pas que l’heure « généralement 13 h Eastern » a été respectée et attend minuit UTC le lendemain de la date imprimée. Aucun de ces délais ne prouve l’heure de première réception machine. L’écart entre fin du mois observé et publication est de 22 à 28 jours : joindre sur le mois lui-même introduirait de l’information future.

| Mois observé | Croissance MoM, première édition | Accélération, première édition | Accélération dans l’édition de décembre |
|---|---:|---:|---:|
| Janvier | +1,602 % | +1,164 point | +0,478 point |
| Février | +1,390 % | **+0,062 point** | **+0,025 point** |
| Juin | +0,083 % | −1,169 point | −1,180 point |
| Novembre | +1,176 % | +0,258 point | +0,258 point |

Avec le seuil de ±0,05 point fixé avant extraction, **février perd son mot « accélération » et devient « stable » dans le millésime de décembre**. Un changement sur 11 classes ; la plus grande révision de la croissance mensuelle est celle de janvier (−0,223 point). Cela justifie de garder la première édition et les mesures de croissance/accélération dans des champs distincts. Onze publications sont onze événements, pas les quelque 8 000 heures sur lesquelles leur état se répète. Sur le train court du token monde, la série mensuelle démarre trop tard pour fonder à elle seule une validation ; prolonger les millésimes avant 2021 sans confondre hebdomadaire et mensuel. Pas de score de direction, aucun nouveau découpage canonique.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/m2vintagepanel_h1_908.py) · [Métriques et empreintes](metrics.json). Deux répliques hors réseau concordantes, onze archives officielles (deux épinglées réutilisées, neuf nouvelles), aucun prix ou résultat par origine publié et réserve 2022–26 fermée.
```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" python research/token_grammar/m2vintagepanel_h1_908.py /chemin/vers/le-cache-h6 /tmp/trame-m2-vintage.json
```
