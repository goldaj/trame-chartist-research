# GRAM · Quand un seul échange peut retourner le token

Figer les 48 premières tentatives du panel préspécifié ([checkpoint](../20261213_world_bitfinex_signed_panel/checkpoint_0048.json)), garder ses 44 fenêtres valides. Lire seulement les archives publiques cachées et vérifier l'empreinte ; aucune donnée de cible.

Par fenêtre, comparer signe de la somme des volumes signés, signe du nombre d’achats moins ventes, majorité des signes par minute. Certificat exact : si le signe agrégé est s, supprimer la plus grosse exécution de ce côté donne le cas le plus défavorable ; observer si un zéro ou une inversion est accessible par suppression d'une seule exécution. Comparator témoin : supprimer la dernière exécution si son horodatage final est unique (pas de choix d’ordre en cas d’égalité). Un certificat structurel n’est pas un avantage prédictif ni un retard observé. Énumérer tous les mots de longueur 1 à 6 sur ±1 et ±2 pour valider ; double rejeu, uniquement statistiques agrégées.
