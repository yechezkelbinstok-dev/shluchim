import importlib.util,sys,json,os
sys.path.insert(0,'.')
for n in ('rashab','ru1915','frierdiker_rebbe','rr1930','poland','france','chicago','paris'):
    s=importlib.util.spec_from_file_location(n,n+'.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); J=m.JOURNEY
    print('\n##',n,'keys',[k for k in J if k in('legs','others','networks')])
    for L in J['legs']:
        print(L['mode'],L['a'],'>',L['b'],L.get('dep','')[:16],L.get('arr','')[:16],'via',[(round(a,2),round(b,2)) if not isinstance(a,str) else a for a,b in L['via']] if L.get('via') and not isinstance(L['via'][0],str) else L.get('via'), {k:v for k,v in L.items() if k not in('a','b','mode','dep','arr','via','xy')} or '')
    for o in J.get('others',[]):
        for L in o['legs']: print('  other',L['mode'],L['a'],'>',L['b'],L.get('dep','')[:16],L.get('via',''))
