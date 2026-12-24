# whole pictures (map and all) of one clip, side by side:  sheet.py CLIP OUT.jpg COLUMNS FRAME...    (four at a time)
import sys,cv2,numpy as np; sys.path.insert(0,'/home/user/shetachim/work/video/atlas'); from multiprocessing import Pool; import film; F=None
def one(f):
    cv2.setNumThreads(1); i=F.draw(f)[...,:3]; i=cv2.resize(np.ascontiguousarray(i),(960,540),interpolation=cv2.INTER_AREA); cv2.putText(i,str(f),(880,24),0,.7,(0,0,200),2); return i
if __name__=='__main__':
    F=film.Film(sys.argv[1]); fr=[min(int(x),len(F.date)-1) for x in sys.argv[4:]]; k=int(sys.argv[3])
    with Pool(4) as p: I=p.map(one,fr,chunksize=1)
    I+=[np.zeros_like(I[0])]*(-len(I)%k); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[a:a+k]) for a in range(0,len(I),k)]))
