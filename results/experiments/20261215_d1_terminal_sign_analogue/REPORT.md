# D1 · Le dernier signe récupère une partie du score perdu, sans dépasser TWIN

| Bras | Précision équilibrée | Brier | Réparées / dégradées vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Analogues directs | 53,902 % | 0,247853 | 132 / 144 |
| Pénalité si dernier signe différent | 54,131 % | 0,247532 | 120 / 126 |
| Témoin à l'avant-dernier signe | 53,249 % | 0,248190 | 110 / 133 |

Le signe terminal améliore l'analogue direct de 0,229 point, IC95 mensuel [−0,879 ; +1,286], et reste 0,390 point sous TWIN. Brier descriptivement meilleur ; aucune amélioration directionnelle robuste. Les 1 826 clôtures cibles sont identiques. Le comparatif principal reproduit également la condition de disponibilité conjointe direct/miroir du parent ; sans cette condition le signe terminal obtient 53,928 %, toujours sous TWIN. Voir [note de reproduction](REPLAY_NOTE.md). Contrôle de frontière UTC passé, fixture de mutation future et empreintes vérifiées ; aucune réserve ouverte, aucune sortie individuelle publiée.
