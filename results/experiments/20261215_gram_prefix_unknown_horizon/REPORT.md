# L’ordre peut être fixé avant une clôture dont le délai n’est pas encore connu

9 417 chemins distincts, dont 1 552 se terminant au pas cinq et 7 865 au pas six. Le test causal n’utilise le délai court que si deux premiers pas non nuls de même signe ont déjà été reçus. Sinon, il protège l’ordre avec le délai restant maximal.

| Information sur la clôture | Mots fermés avant le vrai horizon | Erreurs |
|---|---:|---:|
| Borne causale de délai | 6 780 | 0 |
| Hypothèse fixe de cinq pas | 9 116 | 662 |
| Vraie longueur connue après coup | 6 796 | 0 |

Le calcul causal abandonne seulement 16 fermetures anticipées par rapport à une longueur connue d’avance, sans confondre anticipation et constat. Une durée fixe peut fermer davantage uniquement au prix d’erreurs. C’est une propriété synthétique de la règle et du certificat, pas une amélioration de prévision de marché.
