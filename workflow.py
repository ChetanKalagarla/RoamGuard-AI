"""Mock tool orchestration. The selected sample only fills the form; lookup uses verified identifiers."""
from data import cases
from engine import issue, money, extract
from intelligence import run_agent
import sqlite3


def investigate_customer(ticket, mobile, month, travel):
    records = [c for c in cases().values() if c['mobile'] == mobile.strip() and c['month'] == month.strip()]
    if len(records) != 1:
        return dict(status='Manual review', reason='Subscriber or billing month not found in mock registry.', rows=[], credit=0, total=0, claim=extract(ticket), trace=['Lookup subscriber and bill: no unique match'], extraction_mode='Local validation'), None
    case = records[0]
    result = run_agent(ticket, mobile.strip(), month.strip(), travel, case)
    return result, case


def resolve(result, case, db):
    """Automatically post eligible mock credits and generate simulated notification outbox."""
    if not case or result['status'] == 'Manual review':
        return {'status':'Escalated', 'voucher':None, 'sms':'', 'email':''}
    voucher = None
    if result['credit']:
        try:
            voucher = issue(result, case, db)
        except sqlite3.IntegrityError:
            return {'status':'Duplicate blocked', 'voucher':None, 'sms':'', 'email':''}
        except (ValueError, OSError, sqlite3.Error):
            return {'status':'Credit failed — manual review', 'voucher':None, 'sms':'', 'email':''}
    decision = f'Mock credit of {money(result["credit"])} approved. Reference {voucher}.' if voucher else 'No credit due under the fictional policy.'
    sms = f'Your {case["month"]} roaming dispute was reviewed. {decision}'
    evidence = '\n'.join(f'{x["item"]}: {x["rule"]}; charge {money(x["charge"])}, credit {money(x["credit"])}' for x in result['rows'])
    return {'status':'Mock notification queued', 'voucher':voucher, 'sms':sms, 'email':f'Subject: Roaming dispute resolution\n\n{sms}\n\nEvidence:\n{evidence}'}
