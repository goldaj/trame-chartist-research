# Horloges partagées : 352 possibilités disparaissent une fois la dépendance respectée

[Protocole avant analyse](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Agrégats](metrics.json). 1 944 situations synthétiques, toutes vérifiées contre l’oracle. A et C partagent un offset ; B a le sien. La première contrainte ajoute l’offset relatif à son délai nominal, la seconde le retire. Le même offset doit satisfaire les deux.

| Verdict avec intervalles indépendants | Verdict avec dépendance |
|---|---|
| 1 230 impossibles | 1 230 toujours impossibles |
| 702 possibles non certains | 352 impossibles, 350 encore possibles |
| 12 certains | 12 certains |

Exemple : les trois événements affichent 0, A et C peuvent être décalés de ±1, B est exact. Un modèle à erreurs indépendantes accepte A=−1, B=0, C=1 ; pourtant A et C ont le *même* décalage, donc durée A→C nulle et motif impossible. Il n’y a pas de nouveaux cas certains dans ce montage : chaque liaison a les mêmes extrêmes marginaux, même si les deux exigences existentielles diffèrent.

Le test fournit un contrôle à trois bras (décalage commun, délais indépendants, masque de source) si les garanties d’horloge sont connues et la couverture suffisante. Ne pas supposer qu'un décalage partagé est vrai lorsque des délais de réception peuvent varier par message. Résultats de simulation, ni mesure de latence, ni score BTC.
