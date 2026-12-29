# tryr.py lon lat w gap TAG : whole.py with WHITE RUSSIA there
import sys,os,runpy; sys.path.insert(0,os.getcwd()); S='/tmp/claude-0/s/744041121381/scratchpad/w/'; import film
lo,la,w,g=map(float,sys.argv[1:5]); t=sys.argv[5]; film.REGION['alter_rebbe'][0]=(0,6600,'WHITE RUSSIA',lo,la,w,18,g)
sys.argv=[S+'whole.py','alter_rebbe','0','6595',S+'w1.json',S+f'o1_{t}.json']; runpy.run_path(S+'whole.py',run_name='__main__')
