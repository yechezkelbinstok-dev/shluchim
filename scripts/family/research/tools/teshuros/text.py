# A teshura's PDF -> its text, and how much of it came out whole.
#   Most teshuros carry a real text layer, so no OCR is wanted. A few were set in a font whose
#   final letters (ך ם ן ף ץ) have no mapping: pdftotext silently drops them, turning מרים into מרי
#   and ברוקלין into ברוקלי, which would put wrong names on the tree. pdfminer shows them as
#   (cid:N) instead, so they can be counted and, where the count is small enough, filled in.
#   python3 -I text.py FILE.pdf [FILE.pdf ...]    -> FILE.txt beside each, and a line on each
import sys,os,re,subprocess,collections
HEB=re.compile(r'[\u05d0-\u05ea]')
FIN={'ך':0,'ם':0,'ן':0,'ף':0,'ץ':0}
def poppler(f):
    try: return subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,timeout=300).stdout.decode('utf8','replace')
    except Exception: return ''
def miner(f):
    try:
        from pdfminer.high_level import extract_text
        return extract_text(f)
    except Exception: return ''
def look(f):
    a=poppler(f); b=miner(f)
    cid=collections.Counter(re.findall(r'\(cid:(\d+)\)',b))
    heb=len(HEB.findall(a)); eng=len(re.findall(r'[A-Za-z]',a))
    fin=sum(a.count(k) for k in FIN)
    # a page of Hebrew with no final letters at all is a font whose finals are lost
    broken = heb>200 and fin*40 < heb
    return {'text':a,'hebrew':heb,'english':eng,'finals':fin,'cid':sum(cid.values()),'broken':broken,'words':len(a.split())}
for f in sys.argv[1:]:
    r=look(f)
    out=os.path.splitext(f)[0]+'.txt'
    open(out,'w',encoding='utf8').write(r['text'])
    print('%-44s hebrew %6d  english %6d  finals %5d  unmapped %4d  %s'%(
        os.path.basename(f)[:44],r['hebrew'],r['english'],r['finals'],r['cid'],
        'FINAL LETTERS LOST' if r['broken'] else ('no text layer' if r['words']<40 else 'ok')))
