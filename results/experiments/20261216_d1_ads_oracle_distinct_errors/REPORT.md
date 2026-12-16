# J+1 — L’oracle ADS atteint 61,85 %, mais les dates seules couvrent davantage d’erreurs
Sur les mêmes **106 jours** du premier pilote de printemps 2020, TWIN à 52,75 %. L’oracle, qui sait à l’avance quand corriger TWIN, donne :

| Menu de corrections | Erreurs TWIN couvertes | Plafond rétrospectif |
|---|---:|---:|
| Signes ADS, D+2 et D+3 | 10 | 61,85 % |
| Signes ADS décalés d’une édition | 9 | 60,51 % |
| Calendrier aux mêmes dates, deux côtés | 14 | 65,69 % |

Deux corrections sont communes entre D+2 et D+3. La règle réelle D+2 corrige 7 décisions et en dégrade 4 ; D+3 fait 5 contre 5. Le 61,85 % n'est pas une prédiction et même un décalage d'une édition dépasse 60 % avec les réponses. Le calendrier offre une couverture plus grande par construction, puisqu'il propose les deux côtés : c'est un plafond de couverture, pas une comparaison entre modèles causaux à capacité égale. La difficulté reste de choisir la correction avant de connaître le résultat.

Après reconstruction dans le cloud, les 87 671 bougies H1 pré-2022 ont retrouvé leur empreinte canonique et le NPZ CUT son empreinte brute. Le fichier quotidien reconditionné diffère au niveau des octets mais tous ses tableaux reproduisent **l’empreinte sémantique du D1-39 d’origine**, vérifiée avant le calcul ; dates, étiquettes, seuils et prévisions TWIN correspondent à D1-38. Test UTC passé, aucune réserve ouverte.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](results.json).
