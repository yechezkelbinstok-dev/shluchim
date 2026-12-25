import sys,glob,re; L=dict(alter_rebbe=22377,mitteler_rebbe=4795,tzemach_tzedek=5176,maharash=1801,rashab=10320,frierdiker_rebbe=10613,rr1930=15881,poland=7090,france=6401,chicago=2859,paris=4400)
c,d=sys.argv[1:3]; n=(L[c]+499)//500; sys.exit(0 if len(glob.glob(f'{d}/{c}.?????.mp4'))==n else 1)
