# D1-320 VIEWDRIFT — pas de gain journalier établi pour les vues retardées

[Protocole](../../../research/s3r_d1/PROTOCOL_320_VIEWDRIFT.md) · [Code](../../../research/token_grammar/viewdrift_d1.py) · [Mesures](metrics.json)

| Bras | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| FR et EN + interaction | 54,563 % |
| EN seul | 54,080 % |
| FR seul | 54,326 % |
| Interaction retardée de sept jours supplémentaires | 53,987 % |

Sur 1 826 origines, +0,042 point brut face à TWIN (IC95 mensuel [−0,970 ; +0,993]), 86 décisions changées. Face au témoin ancien : +0,576 point [−0,509 ; +1,616], non établi. Brier 0,247615 contre 0,247736. Les vues utilisées sont des agrégats rétrospectifs : l'hypothèse de sept jours pleins de retard n'est ni un millésime ni un test en temps réel. Pas de nouveau téléchargement, deux calculs CPU identiques, réserve fermée. Ne pas choisir le délai à partir du résultat.
