# GRAM — Un résumé de records restitue exactement les premières touches

Sur 6 561 mots synthétiques de huit lettres, conserver les records stricts avec leurs instants demande **2,83 entrées en moyenne**, huit dans le pire cas. Aucun désaccord avec le trajet complet sur **104 976 requêtes** à deux barrières. La fusion de deux résumés reproduit exactement le résumé direct pour les **59 049 coupures**. On conserve aussi la somme et la durée, indispensables pour replacer le deuxième morceau.

Un résumé qui ne garde que minimum, maximum et somme mélange le sens de la première touche dans **39 des 1 520 groupes** à mêmes extrêmes, somme et paire de barrières. Par exemple deux excursions opposées peuvent atteindre les mêmes bornes, mais dans l'ordre inverse. Un record strict garde cette information et permet de transporter le même token entre plusieurs horizons ou jeux de seuils sans reconstruire le trajet. On n’annonce pas un progrès pour les données dont l’ordre réel est inconnu, ni pour un décodeur de direction.

[Protocole](PROTOCOL.md) · `python run.py` reproduit le test exhaustif. Les seuils restent des paramètres connus du lecteur ; ne pas choisir la réponse après coup.