# D1-1086 — Port quotidien

Port exact de H1-1186 sur journées UTC formées de 24 bougies clôturées. Mécanisme de réception périodique inchangé (délais 1–4, 8 lettres, référence aux 24 antérieures). Le résidu ne voit que les réceptions annoncées dans le préfixe. Contrôles histogramme, durée, collision absolue, sans moyenne entière et ordre inversé. Même seuil d’au moins 40 clôtures actives TRAIN. 40 motifs minimum en TRAIN par bras, sinon TWIN non corrigé. 1 826 jours ; coupe UTC t−2j ; embargo 20j ; précontrôle UTC, deux rejeux, réserve fermée.
