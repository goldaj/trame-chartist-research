# GRAM · Le résidu des boucles effacées contient de l’ordre à front fixé

[Protocole](PROTOCOL.md) · [Code](check.js) · [Métriques](metrics.json)

Sur **33 876** fronts de pile, effacer les boucles retire au moins un pas intérieur dans **7 964** cas ; la différence d’aire est non nulle dans **6 860**. Retirer zéro pas laisse toujours un résidu nul ; retirer des pas ne garantit pas de résidu (1 104 zéros). Lorsqu’il est non nul, son signe est opposé au dernier pas sur 5 602 cas et à l’aire de pile sur seulement 340. Le dernier pas est donc un contrôle particulièrement informatif, même si les variables ne sont pas équivalentes.

Collision : `−1,+2,+2,−2,−1` et `−1,−1,+1,+2,−1` ferment au pas 5, même ancre 0, même longueur brute 5, même pile de deux niveaux internes, même dernier pas −1 et aire de pile nulle. Le résidu vaut **+4** puis **−3**. L’information est distincte du simple volume de pas effacés ; elle ne prédit rien avant un test. Transfert conseillé : à mêmes fronts, comparer résidu, aire de pile, dernier pas et longueur effacée, sans enrichir le décodeur. Rejouer `node check.js`, aucun cours, fit ni réserve.