# WORLD — Chaîne GDPNow de décembre 2021 reconstituée sans mélange de trimestres
Les **six éditions** de l’[index ALFRED GDPNow](https://alfred.stlouisfed.org/release?rid=386&soid=91&ob=rd&od=asc) ont été récupérées via leurs pages HTML, avec titre, série exacte GDPNOW et trimestre T4 2021 vérifiés. Les deux dates contrôlées précédemment ont les mêmes chiffres et les mêmes empreintes complètes. Révisions d’une édition indexée à la suivante : **−1,1011 ; +0,0842 ; −1,7519 ; +0,1902 ; +0,4807 points** de croissance annualisée. Deux baisses, trois hausses, aucun changement de trimestre.

Cas important pour le token macro : le [15 décembre](https://alfred.stlouisfed.org/release?rid=386&rd=2021-12-15) introduit une baisse de 1,7519 point, puis le [16 décembre](https://alfred.stlouisfed.org/release?rid=386&rd=2021-12-16) une hausse de 0,1902. Fusionner les deux dates donnerait le signe négatif du cumul et masquerait la deuxième direction. Séparer chaque édition du délai depuis l'édition précédente. L'heure de première réception n'est toujours pas connue ; une future jointure prudente doit attendre la fin du jour américain et inclure un témoin de calendrier. Six éditions d'un même mois ne suffisent pas à tester la direction BTC.

Aucune jointure, aucun modèle ou score, aucune réserve utilisée.

[Protocole avant récupération](PROTOCOL.md) · [Code](check.py) · [Éditions et empreintes](results.json).
