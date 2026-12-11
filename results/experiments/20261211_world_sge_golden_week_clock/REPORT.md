# WORLD — SGE : une journée peut perdre toute sa séance de nuit

L’[annonce 2021 de la SGE](https://en.sge.com.cn/eng_news_Announcement/10000124?ylflag=1) ferme la bourse du 1 au 7 octobre, sans séance nocturne le 30 septembre. Les [heures de négociation SGE](https://en.sge.com.cn/upload/file/201703/24/v86eym0qPg4YZJtC.pdf#page=27) donnent une dernière fermeture de séance le **30 septembre à 07 h 30 UTC**, et première ouverture de jour le **8 octobre à 01 h UTC**, soit **185 h 30**. Il s’agit d’heures de calendrier, non d’horodatages de transactions.

La [note sur les rapports quotidiens SGE](https://en.sge.com.cn/h5_data_DailyReport?end_date=2025-09-24&inst_ids=&p=&start_date=2025-09-24) distingue le premier jour après férié, qui ne comprend que la plage de jour. Les deux segments de négociation effectifs de cette plage totalisent **4 h 30** (2 h 30 + 2 h), contre **11 h** avec les 6 h 30 de nuit usuelles. Une comparaison naïve du volume du même jour contre les jours ordinaires mêlerait donc activité et longueur de séance. Conserver un masque nuit absente et un témoin volume par heure négociable. Le bulletin d’après réouverture et sa première heure publique restent à récupérer ; aucun prix ni score BTC.

[Calcul d’horloge](METRICS.json).
