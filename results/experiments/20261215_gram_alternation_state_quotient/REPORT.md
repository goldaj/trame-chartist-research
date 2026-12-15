# GRAM · Les alternances exigent une mémoire que la durée et le solde ne portent pas

La coupe adaptative ferme au retour à zéro après au moins deux changements de signe ou au huitième pas. Deux préfixes de même durée, même solde, même premier signe et même histogramme donnent deux résultats opposés au même prochain symbole : **−−+ suivi de + ne ferme rien, −+− suivi de + ferme un jeton de longueur 4**. Le second préfixe ne doit donc pas être regroupé avec le premier si l'on souhaite préserver cette règle de fermeture.

| Automate | États observables avant minimisation | États minimaux avec sorties strictement préservées | Plus long suffixe nécessaire pour distinguer une paire |
|---|---:|---:|---:|
| Coupe à huit avec les mêmes champs de sortie | 107 | 49 | 7 |
| Retour alterné ou coupe à huit | 95 | **61** | 5 |

Le calcul réunit 95 états adaptatifs en 61, soit −35,8 % de contexte d'exécution par rapport à la représentation initiale pour cette grammaire. La règle demande toutefois 12 états de plus que le témoin fixe après minimisation (+24,5 %). Un résumé âge+solde donne seulement 36 états au total, mais fusionne des états causant réellement deux sorties. Le nombre de combinaisons nominales d'une grammaire n'est donc ni sa mémoire minimale ni une mesure de sa valeur prédictive.

Certificat : mêmes sorties pour chaque symbole et mêmes classes d'états suivants, donc égalité pour toute continuation par induction; recherche d'un suffixe séparateur pour chacune des 1 830 paires encore distinctes, au plus cinq pas. Rejeu supplémentaire sur 8 192 mots de 13 pas, identique au pas près pour les deux automates. Cette minimalité concerne uniquement les sorties fixées (durée, premier signe, signe du solde, raison); elle changerait si l'on supprimait un champ. Aucun score BTC.

[Protocole](PROTOCOL.md) gelé au commit `37ecf0a7baa0561e862c523fb716713daa6cf17a`. `python check.py`, [comptes et collision](metrics.json). Réserve fermée.