# VALID · Vérifier seulement les désaccords ne suffit pas pour certifier 60 %

Sur 1 826 jours J+1, on simule un audit où le vrai signe n'est vérifié que lorsque le candidat et TWIN prédisent des sens opposés. Les jours d'accord ne changent pas le nombre de corrections contre TWIN, mais ils déterminent les dénominateurs des deux classes. Ils déterminent aussi les succès absolus communs. Résultat : **pour deux des trois témoins, l’audit des désaccords seul ne prouve même pas le sens de l’écart**. Exemple « prix seul » : écart réel −2,75 pp, mais de −15,06 à +0,45 pp si seuls les 409 désaccords ont un label vérifié.

| Candidat J+1 (2017–21) | BA complète | Écart possible à TWIN avec désaccords seuls | Avec 25 % des accords vérifiés en plus | BA absolue possible après 50 % des accords vérifiés |
|---|---:|---:|---:|---:|
| Volume seul | 53,46 % | [−25,79 ; −0,72] pp | [−3,89 ; −0,72] pp | [26,74 ; 75,04] % |
| Prix seul | 51,77 % | [−15,06 ; +0,45] pp | [−7,90 ; −0,80] pp | [30,90 ; 69,85] % |
| Retard 3h | 51,17 % | [−16,53 ; +0,07] pp | [−9,19 ; −1,19] pp | [30,77 ; 69,17] % |

Le complément, pris chronologiquement et séparément par côté prédit, suffit sur le lot complet à identifier le sens de l’écart, mais **pas à exclure 60 % absolus** si l’on ignore les autres réponses. En 2020 seul, ajouter le premier quart des accords ne suffit même pas à identifier le sens de l’écart pour prix seul et retard 3h. Ces bornes sont exactes sans hypothèse sur les jours non vérifiés, pas des IC. Pour la future confirmation indépendante, vérifier toutes les cibles ou préspécifier un plan représentatif qui couvre aussi les accords et reporte l'incertitude d'échantillonnage. Ne pas optimiser le plan après lecture des résultats.

[Protocole](PROTOCOL.md) fixé au commit `0bb02d37b80a16fc21ac6e9a23892a4d39d400e8`. Seuils natifs rejoués pour TWIN (54,521 %) et les trois témoins, à 10⁻¹⁴ près. Bornes vérifiées sur 4 064 cas synthétiques par énumération. Aucun ajustement, aucune réserve. Rejeu `python check.py <prédictions-TWIN-épinglées.npz>`; [scores](metrics.json), [code](check.py).