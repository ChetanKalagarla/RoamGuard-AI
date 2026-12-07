from datetime import datetime
from decimal import Decimal
import re, sqlite3, hashlib

POLICY={'covered':100,'border':100,'goodwill':30,'valid':0}
def dt(s): return datetime.fromisoformat(s.replace('Z','+00:00'))
def money(p): return f'₹{Decimal(p)/100:,.2f}'
def extract(ticket):
    account=re.search(r'\bACC-\d{3}\b',ticket,re.I)
    items=re.findall(r'\bLI-\d+\b',ticket,re.I)
    return {'account':account.group().upper() if account else '', 'items':list(dict.fromkeys(i.upper() for i in items)), 'reason':ticket.strip()}
def investigate(ticket,mobile,month,travel,case):
    claim=extract(ticket); trace=['Extract complaint','Fetch subscriber, bill, activation, pack and CDR records']; rows=[]
    def fail(reason): return dict(status='Manual review',reason=reason,rows=[],credit=0,total=0,trace=trace,claim=claim)
    if not ticket.strip() or mobile!=case['mobile'] or month!=case['month'] or claim['account']!=case['account']: return fail('Subscriber or bill identity could not be verified.')
    if travel[0]>travel[1]: return fail('Contradictory travel dates.')
    if not claim['items'] or not set(claim['items'])<=set(x['id'] for x in case['lines']): return fail('Disputed line items are missing or unknown.')
    trace.append('Cross-match evidence')
    for line in case['lines']:
        if line['id'] not in claim['items']: continue
        c=case['cdr'].get(line['id'])
        if not c or c['tower'] not in case['towers'] or not case['activation']: return fail('Required CDR, tower or activation evidence missing.')
        start,end=dt(c['start']),dt(c['end']); tower=case['towers'][c['tower']]
        if end<=start or start<dt(case['activation']): return fail('Contradictory session timestamps.')
        if start.strftime('%Y-%m')!=month: return fail('Session outside disputed month.')
        if tower['country']=='IN': return fail('Domestic session billed as roaming; investigate manually.')
        covered=any(dt(p['start'])<=start and end<=dt(p['end']) and tower['country']==p['country'] for p in case['packs'])
        overlap=any(start<dt(p['end']) and end>dt(p['start']) and tower['country']==p['country'] for p in case['packs'])
        if overlap and not covered: return fail('Session crosses pack boundary; split rated records required.')
        in_travel=travel[0]<=start.date()<=travel[1]
        border=tower['border'] and tower['adjacent_circle']==case['home'] and c['domestic_location_verified'] and not in_travel
        if covered: rule='covered'
        elif border: rule='border'
        elif not in_travel and case['first_time'] and c['domestic_location_verified']: rule='goodwill'
        elif in_travel: rule='valid'
        else: return fail('Travel and network evidence disagree.')
        amount=line['paise']; credit=amount*POLICY[rule]//100
        rows.append(dict(item=line['id'],start=c['start'],end=c['end'],tower=c['tower'],country=tower['country'],rule=rule,charge=amount,credit=credit))
    total=sum(r['charge'] for r in rows); credit=sum(r['credit'] for r in rows)
    trace.append('Evaluate fictional policy and calculate integer-paise credit')
    return dict(status='Full waiver' if credit==total else 'Partial waiver' if credit else 'No waiver',reason='Evidence reconciled using demo policy.',rows=rows,credit=credit,total=total,trace=trace,claim=claim)
def issue(result,case,db):
    if result['status']=='Manual review' or result['credit']<=0: raise ValueError('No eligible credit')
    key=hashlib.sha256((case['account']+case['month']+','.join(sorted(r['item'] for r in result['rows']))).encode()).hexdigest()[:16]
    with sqlite3.connect(db) as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS credits (account TEXT, month TEXT, item TEXT, voucher TEXT, PRIMARY KEY(account,month,item))')
        for r in result['rows']:
            if r['credit']:
                conn.execute('INSERT INTO credits VALUES(?,?,?,?)',(case['account'],case['month'],r['item'],key))
    return 'RG-'+key.upper()
