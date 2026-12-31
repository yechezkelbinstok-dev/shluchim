S=/tmp/claude-0/s/744041121381/scratchpad; cd $S/ex; D="drop=Dubrovna,Kopust,Klimovitch,Bychov,Yanovitch,Velizh,Rudnia,Disna,Dokshitz,Smorgon,Novardok,Keidan,Birzh,Vilkomir,Sapozhok,Krasne,Piena,Livni,Surazh,Tiktin,Starodub,Zhlobin,Kalish,Krakow,Horodishtch,Lutzk,Zamoshtch,Lublin"
bash $S/w/part.sh 1 rashab 0 2560 ra1 ma "$D" "none" "must=Nikolaev" "force=Nikolaev:1/6/7" > $S/w/p/log_ra1 2>&1
bash $S/w/part.sh 1 rashab 2560 10333 ra2 ra1 "$D,Liadi" "none" "show=Rostov,Lubavitch" "must=Orel,Nikolaev,Rostov,Lubavitch,Vitebsk,Kiev" "force=Lubavitch:7" > $S/w/p/log_ra2 2>&1
