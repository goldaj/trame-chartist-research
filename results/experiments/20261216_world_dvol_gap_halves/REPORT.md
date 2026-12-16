# WORLD · DVOL : avril et juin récupérés, reste la seconde moitié d’octobre

| Mois repris en deux tranches | Heures acceptées | Heure de chevauchement identique | Manque dans cette collecte |
|---|---:|---:|---:|
| Avril 2021 | 720 / 720 | 1 / 1 | 0 |
| Juin 2021 | 720 / 720 | 1 / 1 | 0 |
| Octobre 2021 | 361 / 744 | Pas de seconde réponse HTTP | 383 h |

Les cinq réponses HTTP 200 ne comportent ni ligne invalidée ni doublon interne, et n’indiquent pas de pagination. La seconde moitié d’octobre n’a donné **aucune réponse HTTP** ; cela ne prouve pas une absence dans le fichier d’origine. La collecte vérifie **1 801 heures nouvelles**. Ajoutées aux 4 415 documentées au [lot précédent](../20261216_world_dvol_monthly_coverage/REPORT.md), elles donnent **6 216 / 6 599 heures attestées par les comptes et empreintes des deux lots (94,2 %)**.

**Un jeu local intégral n’est pas encore assemblé** : les six paquets antérieurs et les petits échantillons de comparaison n’étaient pas présents dans l’espace d’exécution de ce cycle. Les cinq paquets nouvellement reçus ont été conservés à part. Il faut récupérer la portion 16–31 octobre par semaines et restaurer ou retélécharger seulement les anciens fichiers nécessaires, en exigeant leurs empreintes ou en déclarant un millésime différent. Rien n’a été interpolé et aucun OHLC n’est redistribué. Aucune preuve de première réception en 2021, aucun score ni lecture de réserve.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes et empreintes](results.json), commande `python check.py dossier_local_halves ../20261216_world_dvol_monthly_coverage/results.json dossier_local_mois dossier_local_grille`.
