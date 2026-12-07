from data import cases
from workflow import investigate_customer, resolve

def test_automatic_credit(tmp_path):
    c=cases()['Mixed charges']; r,verified=investigate_customer(c['ticket'],c['mobile'],c['month'],c['travel']); db=tmp_path/'db'
    out=resolve(r,verified,db)
    assert out['voucher'].startswith('RG-') and '4,000.00' in out['sms']
    assert resolve(r,verified,db)['status']=='Duplicate blocked'

def test_missing_evidence_no_notification(tmp_path):
    c=cases()['Missing CDR']; r,verified=investigate_customer(c['ticket'],c['mobile'],c['month'],c['travel']); out=resolve(r,verified,tmp_path/'db')
    assert out['status']=='Escalated' and not out['sms'] and not out['voucher']

def test_unknown_subscriber():
    c=cases()['Mixed charges']; r,verified=investigate_customer(c['ticket'],'0000000000',c['month'],c['travel']); assert verified is None and r['status']=='Manual review'

def test_wrong_account():
    c=cases()['Mixed charges']; r,_=investigate_customer(c['ticket'].replace('ACC-101','ACC-102'),c['mobile'],c['month'],c['travel']); assert r['status']=='Manual review'
