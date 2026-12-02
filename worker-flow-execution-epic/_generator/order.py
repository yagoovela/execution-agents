# -*- coding: utf-8 -*-
ORDER = ['S7','S1','S4','S5','C3','S2','S3','S8','E3','A1','A1B','A1C','D2','A2','A3','A4','A5','A6','S6','A8','A9','A10','D1','B1','B2','B3','B3B','B4','E1','E2','E5','S6B','E3B','S8B','S10','S11','S4B','A11','S9','A13','A7','A14','A6B','B5','B6','B7','B7B','E4','E4B','A9B','E5B','S8C','A9C','B4C','B4D','B4E','B4F','B4B','A14B','C1','C2']
WAVE = {}
for w,codes in [(0,['S7','S1','S4','S5','C3']),(1,['S2','S3','S8','E3']),
                (2,['A1','A1B','A1C','D2','A2','A3']),(3,['A4','A5','A6','S6','A8','A9','A10','D1']),
                (4,['B1','B2','B3','B3B','B4','E1','E5']),(5,['E2','S6B','E3B','S8B','S10','S11','S4B','A11','S9','A13','A7','A14','A6B','B5','B6','B7','B7B','E4','E4B','A9B','E5B','S8C','A9C','B4C','B4D','B4E','B4F','B4B','A14B']),(6,['C1','C2'])]:
    for c in codes: WAVE[c]=w
PHASE={'S1':'fase-3h','S2':'fase-3','S3':'fase-3','S4':'fase-3h','S5':'transversais',
 'S6':'transversais','S7':'fase-1','S8':'fase-1','A1':'transversais','A2':'transversais',
 'A3':'transversais','A4':'fase-3','A5':'fase-3','A6':'fase-3','A7':'fase-3h','A8':'fase-1',
 'A9':'fase-4','B1':'fase-2','B2':'fase-2','B3':'fase-2','B3B':'fase-2','B4':'fase-3','B5':'fase-3',
 'B6':'fase-3h','B7':'fase-1','C1':'transversais','C2':'transversais','C3':'fase-6',
 'D1':'fase-6','D2':'fase-6','E1':'fase-4','E2':'fase-5','E3':'fase-3',
 'A11':'transversais','A13':'fase-4','A14':'fase-3h','A6B':'fase-3','S6B':'transversais','A1B':'transversais','A1C':'transversais','A10':'transversais','E5':'transversais','E4':'transversais',
 'E3B':'fase-3','S8B':'fase-1','S10':'transversais','S11':'fase-3','S4B':'fase-3h','S9':'transversais','B7B':'fase-1','E4B':'transversais','A9B':'fase-4','E5B':'transversais','S8C':'fase-1','A9C':'fase-4','B4C':'fase-2','B4D':'fase-2','B4E':'fase-3','B4F':'fase-3','B4B':'fase-3','A14B':'fase-3h'}
def nav(code, titles):
    i = ORDER.index(code)
    prev = ORDER[i-1] if i>0 else None
    nxt  = ORDER[i+1] if i<len(ORDER)-1 else None
    out = {}
    if prev:
        t = titles[prev]
        out['prev'] = ('task-%s.html'%prev, ('← %s — %s'%(prev,t[0]), '← %s — %s'%(prev,t[1])))
    if nxt:
        t = titles[nxt]
        out['next'] = ('task-%s.html'%nxt, ('Next: %s — %s →'%(nxt,t[0]), 'Próxima: %s — %s →'%(nxt,t[1])))
    out['phase'] = (PHASE[code]+'.html', ('Where this lands in the flow →','Onde isto entra no fluxo →'))
    out['wave'] = WAVE[code]
    return out
