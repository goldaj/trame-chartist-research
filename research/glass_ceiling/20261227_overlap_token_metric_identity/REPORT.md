# Métrique des tokens chevauchants : l'information déjà connue

[Protocole](PROTOCOL.md) gelé au commit 3e57f952ff8a39e6bc6ed0821062f46fdc4a4386. 2032 fixtures exhaustives PASS, 16 rejeux diagnostiques (un seul LAST fit), 2905 TRAIN et 731 jours historiques TEST. Aucun nouveau candidat ni gain déclaré.

**Identité exacte.** Si le mot suivant est une fenêtre glissante de L signes, ses L−1 premiers signes sont déjà observés. Copier ces signes et prédire le dernier donne, origine par origine, un nombre de lettres correctes L−1+I(dernier correct). Donc précision lettre = 1−(1−accuracy du signe nouveau)/L ; exactitude du mot = accuracy du signe inconnu. Même identité après moyenne par classe du signe nouveau : précision équilibrée des lettres =1−(1−BA du nouveau signe)/L. Le score mot exact brut n'est pas nécessairement BA.

| L | Règle | BA signe nouveau | Mot exact brut | Lettres équilibrées |
|---:|---|---:|---:|---:|
| 2 | ALWAYS0 | 50.000 % | 45.554 % | 75.000 % |
| 2 | ALWAYS1 | 50.000 % | 54.446 % | 75.000 % |
| 2 | PERSIST | 42.638 % | 43.092 % | 71.319 % |
| 2 | LAST | 57.362 % | 56.908 % | 78.681 % |
| 4 | ALWAYS0 | 50.000 % | 45.554 % | 87.500 % |
| 4 | ALWAYS1 | 50.000 % | 54.446 % | 87.500 % |
| 4 | PERSIST | 42.638 % | 43.092 % | 85.660 % |
| 4 | LAST | 57.362 % | 56.908 % | 89.340 % |
| 8 | ALWAYS0 | 50.000 % | 45.554 % | 93.750 % |
| 8 | ALWAYS1 | 50.000 % | 54.446 % | 93.750 % |
| 8 | PERSIST | 42.638 % | 43.092 % | 92.830 % |
| 8 | LAST | 57.362 % | 56.908 % | 94.670 % |
| 16 | ALWAYS0 | 50.000 % | 45.554 % | 96.875 % |
| 16 | ALWAYS1 | 50.000 % | 54.446 % | 96.875 % |
| 16 | PERSIST | 42.638 % | 43.092 % | 96.415 % |
| 16 | LAST | 57.362 % | 56.908 % | 97.335 % |

L=16 : un prédicteur constant (BA50 %) annonce déjà 96,875 % de lettres correctes équilibrées. LAST atteint 97,335 % de lettres, mais toujours exactement 57,362 % BA du signe nouveau et 56,908 % de mots exacts bruts, quelle que soit L. **Allonger le token peut gonfler artificiellement une métrique de réussite proche de 100 %.** Si le token est non chevauchant ou comporte des informations nouvelles, il faut mesurer ces éléments distinctement, sans les assimiler à cette identité. Cela illustre pourquoi l'objectif TRAME doit rester la direction de la prochaine clôture, le token complet peut être une métrique auxiliaire. [Agrégats](metrics.json), [code](run.js), aucun cas, prix, poids publiés. Réserve fermée.
