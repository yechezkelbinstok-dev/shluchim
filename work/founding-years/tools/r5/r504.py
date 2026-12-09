# Batch r5-04 (Dec 9): undo the "there by" years. Owner, Dec 9: a directory or archived-site copy only shows a place
# existed by then ("get rid of the ones that are not actually legit"); even a gap between two copies is weak, since a
# directory may not have known about a place. So 37 first mentions from r5-02/r5-03 (and Krefeld, r5-01) and the
# 4 od-03 listings that had no year before (Wellington, Hamilton, Montpellier, Bryansk) go back to their earlier
# state, with the evidence kept in the note as a lead. The od-03 corrections of years later than the 1984 almanac stay.
# python3 -I work/founding-years/tools/r5/r504.py > work/founding-years/batches/r5-04.json
import json, subprocess
def at(rev): return json.loads(subprocess.check_output(['git', 'show', rev + ':data/founding-years.json']))['centers']
now = json.load(open('data/founding-years.json', encoding='utf-8'))['centers']
B5, B3 = at('090efb5'), at('3cf011d')
ids5 = [k for n in ('r5-02', 'r5-03') for k, v in json.load(open(f'work/founding-years/batches/{n}.json')).items()
        if v['how'] == 'first-mention'] + ['2659350']
ids3 = ['6776293', '117791', '117840', '118244']
out = {}
for ids, old in ((ids5, B5), (ids3, B3)):
    for i in ids:
        e = dict(old[i]); n = now[i]['note']
        ev = n.split(' Before:')[0]
        for cut in ("Owner, Dec 9: a directory listing is a snapshot in time, so the center was there by then ('change "
                    "that ... If anything later on you should research it'). ",):
            ev = ev.replace(cut, '')
        ev = ev.replace(f"First mention: {now[i]['year']}, the earliest dated mention found (the start may be earlier; "
                        "to research). ", '')
        if old is B3:  # the directory line is already in the earlier note
            e['note'] = (f"Not a start year (Dec 9): the old directory line only shows it existed by {now[i]['year']}. "
                         + (e.get('note') or '')).strip()
        else:
            e['note'] = (f"Lead (not a start year; it only shows the place existed by {now[i]['year']}): {ev.strip()} "
                         + (e.get('note') or '')).strip()
        out[i] = e
json.dump(out, open('/dev/stdout', 'w'), ensure_ascii=False, indent=1)
