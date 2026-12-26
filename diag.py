import gzip,re,glob,collections
import xml.etree.ElementTree as ET
K=re.compile(r"polizz|assicura|assistenza|manutenz|caldaia|servizi[oi] aggiunt|abbona|acquist|telefon|fibra|internet|\bsim\b|tesserat|cliente mobile",re.I)
loc=lambda t:t.split('}')[-1]
for f in sorted(glob.glob('grezzi/*/offerte_*_ml.gz')):
    r=ET.fromstring(gzip.open(f).read()); off=[e for e in r.iter() if loc(e.tag).lower()=='offerta']
    print('#####',f,len(off))
    tags=collections.Counter(loc(x.tag) for o in off for x in o.iter()); print([t for t in tags])
    n=0
    for o in off:
        t=ET.tostring(o,encoding='unicode')
        if re.search('Prezzo Fisso Ultra',t): print('IREN',re.sub(r'\s+',' ',re.sub(r'ns\d+:','',t))[:5500])
    c=collections.Counter()
    for o in off:
        nome=next((x.text for x in o.iter() if loc(x.tag)=='NOME_OFFERTA'),'')
        tc=next((x.text for x in o.iter() if loc(x.tag)=='TIPO_CLIENTE'),'')
        if tc!='01': continue
        for b in o.iter():
            if loc(b.tag) in('ProdottiServiziAggiuntivi','CondizioniContrattuali','Sconto','DettaglioOfferta'):
                s=' | '.join(f"{loc(x.tag)}={(x.text or '').strip()}" for x in b.iter() if (x.text or '').strip())
                if loc(b.tag)=='ProdottiServiziAggiuntivi' or K.search(s): c[(loc(b.tag),nome[:60],s[:420])]+=1
    for (a,b_,s),k in sorted(c.items()): print(a[:9],'~',b_,'~',s)
