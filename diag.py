import sys,re,json
sys.path.insert(0,'scripts')
import aggiorna as A
from pathlib import Path
A.prepara_cache(Path('grezzi')); ar=A.Archivio(); ar.assicura(forza=True)
near=re.compile(r"contestual|congiunt|abbinat|acquist\w+ (?:di|del|i|il|la|un)\b|polizz|a condizione che|solo se|titolar\w+ di|fibra|caldaia",re.I)
for c in('luce','gas','dual'):
    of,_=ar.cerca(commodity=c,tipo_cliente='domestico',residente=True)
    pres=[o for o in of if not(o.get('sottoscrivibile_singolarmente') is False or A.riservata(o))]
    if c!='dual': print('KEYS',c,list(pres[0]))
    if c=='gas':
        o=[o for o in of if 'ULTRA GAS' in (o.get('nome')or'').upper()]; print('IREN',json.dumps(o[0],ensure_ascii=False,default=str)[:5000] if o else 'manca')
    v=[(o,A.vincolata(o)) for o in pres]
    print('TOT',c,len(pres),'vincolate',sum(1 for _,x in v if x))
    for o,x in v:
        if x: print('VINC',c,o['venditore'],'~',o['nome'],'~',x[:230])
    seen=set()
    for o,x in v:
        if x: continue
        for t in re.findall(r'[^"]{40,}',json.dumps(o,ensure_ascii=False,default=str)):
            m=near.search(t)
            if m:
                k=t[max(0,m.start()-110):m.end()+130]
                if k[:80] in seen: continue
                seen.add(k[:80]); print('NEAR',c,o['nome'][:40],'~',k)
