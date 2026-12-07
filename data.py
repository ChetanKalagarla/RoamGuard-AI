from copy import deepcopy
from datetime import date

def cases():
    base=dict(account='ACC-101',mobile='9000000101',month='2026-11',home='Punjab',activation='2026-11-01T00:00:00Z',first_time=False,lines=[{'id':'LI-1','paise':400000},{'id':'LI-2','paise':150000}],packs=[{'start':'2026-11-10T00:00:00Z','end':'2026-11-11T00:00:00Z','country':'AE'}],towers={'AE-101':{'country':'AE','border':False,'adjacent_circle':''},'PK-B01':{'country':'PK','border':True,'adjacent_circle':'Punjab'}},cdr={'LI-1':{'start':'2026-11-10T02:00:00Z','end':'2026-11-10T03:00:00Z','tower':'AE-101','domestic_location_verified':False},'LI-2':{'start':'2026-11-12T02:00:00Z','end':'2026-11-12T03:00:00Z','tower':'AE-101','domestic_location_verified':False}},travel=(date(2026,11,10),date(2026,11,12)))
    out={}
    for i,name in enumerate(['Mixed charges','Covered pack','Valid roaming','Border latching','Missing CDR','Pack boundary','First-time goodwill']):
        c=deepcopy(base); c['account']=f'ACC-{101+i}'; c['mobile']=f'90000001{1+i:02d}'
        if i in (1,3,4,5,6): c['lines']=c['lines'][:1]
        if i==2: c['lines']=c['lines'][1:]
        if i==3: c['cdr']['LI-1'].update(tower='PK-B01',domestic_location_verified=True); c['travel']=(date(2026,11,20),date(2026,11,21))
        if i==4: c['cdr']={}
        if i==5: c['cdr']['LI-1']['end']='2026-11-11T01:00:00Z'
        if i==6: c['packs']=[]; c['first_time']=True; c['cdr']['LI-1']['domestic_location_verified']=True; c['travel']=(date(2026,11,20),date(2026,11,21))
        c['ticket']=f"Account {c['account']}: Please investigate unexpected international roaming charges on "+', '.join(x['id'] for x in c['lines'])+'.'; out[name]=c
    return out
