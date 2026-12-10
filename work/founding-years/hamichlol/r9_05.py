# Batch r9-05 (Dec 10): bounds from the Rebbe's letters for Morocco's branches (owner: "Didn't you already sweep the
# igres????"). The Dec 8 sweep (rebbesletters corpus, 5705-5737) was re-grepped for each branch city; no opening dates.
#   python3 -I work/founding-years/hamichlol/r9_05.py  -> work/founding-years/batches/r9-05.json, applied with add.py
import sys
sys.path.insert(0, 'work/founding-years/world')
from common import keep, dump

Q = ("The Rebbe's letters (Igros Kodesh vol. 8, letter 2427, 5714, the rebbesletters.com corpus, re-read Dec 10): "
     "'ראיתי בדו\"ח הנ\"ל שמזכירים כעיירות ראשיות את עיר פאס, דאר-לבידא, מוגדור, פור-ליוטי, שע\"ע כנראה לא השתדלו "
     "מליובאוויטש להוודע אדות מצב החינוך שם' (the report names Fes, Casablanca, Mogador and Port-Lyautey, now Kenitra, "
     "as main towns where Lubavitch apparently had not yet looked into the state of education). So this branch came "
     "after 1953-54; no letter up to 5737 dates its opening, so still no year.")
B = dict([keep('119537', Q, after=1954), keep('119541', Q, after=1954)])

if __name__ == '__main__':
    dump(B, 'work/founding-years/batches/r9-05.json')
