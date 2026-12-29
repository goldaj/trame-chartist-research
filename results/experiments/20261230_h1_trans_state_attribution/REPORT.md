# H+1 — les neuf réparations TRANS viennent d'un seul état rare

[Préenregistrement](PREREG.md) · [Code](run.py) · [Agrégats](metrics.json). 30 déc. 2026. **Diagnostic, aucun nouveau modèle ou score à compter.** Deux exécutions identiques (0,939 s et 0,773 s), SHA256 `aa15d1f9765988129d4ede44ec3ac5834d68a991858f391940594dc0f849610d` fichier JSON trié, 16 SHA d'archives, 364 préfixes, 4/4 BA des deux têtes sur les deux fenêtres conformes au parent. Réserve 2022–26 fermée.

TRANS utilise le dernier signe et le nombre de transitions parmi huit directions. Pour 14 états sur 16, les décisions sont égales à LAST ajusté. Les deux états potentiellement différents :

| Code | Sens de l'état | TRAIN classe0/1 | Marge exacte produit croisé | Vote TRANS vs LAST | Moitié TRAIN ancienne / récente |
|---|---|---:|---:|---|---|
| 7 | Dernière non-hausse, sept transitions : alternance stricte des huit signes | 15/14 | −6 145 | 0 vs 1 | 5/7 → vote1 ; 10/7 → vote0 |
| 8 | Dernière hausse, zéro transition : huit hausses | 0/0 | +39 | 1 vs 0 | absent / absent |

Le signe de marge du code 7 change entre les moitiés TRAIN (+8 585, −11 506). Le code8 n'a **aucune occurrence TRAIN** ; son choix résulte du lissage et des effectifs globaux de classe, pas d'un signal observé dans l'état. Ne pas traiter une décision issue exclusivement du pseudo-compte comme une règle de marché.

| Fenêtre | Code7 : réparations / dommages | Code8 : réparations / dommages | Effectifs code7 / univers |
|---|---:|---:|---:|
| CAL 2018 S2 | 14/19 | 0/1 | 33/4 416 |
| MONITOR août–sept 2019 | 5/7 | 0/0 | 12/1 335 |
| MONITOR nov.–déc. 2019 | 9/0 | 0/0 | 9/1 335 |

**Les neuf réparations récentes viennent intégralement d'un seul mot strictement alternant**, terminé par une non-hausse ; toutes sont de classe 0. Le même état est défavorable en CAL et dans le bloc plus ancien. Les deux fenêtres n'offrent que 21 cas de cet état (0,787 % de 2 670 heures). La faisabilité du signal n'est pas réfutée en général, mais la stabilité et la couverture de ce candidat sont insuffisantes ; ne pas isoler ce cas pour retoucher la règle sur le MONITOR. Même si les 9 réparations récentes devaient être toujours parfaites, elles ne ferment pas l'écart de 57,019 % à 60 % à elles seules.

Autre contrôle : la tête LAST ajustée TRAIN est le **complément de la persistance brute sur les 2 670/2 670 heures**. BA brute 45,046 % puis 42,981 %, ajustée 54,954 puis 57,019 %. Voir [sémantique J1](../20261229_d1_last_semantics_audit/REPORT.md), cas indépendant H1, sans inversion du score ni modification de la méthode. Il est donc essentiel de comparer les corrections à LAST ajusté, pas à une copie du signe brut. Aucun retour ou prédiction individuelle publié.
