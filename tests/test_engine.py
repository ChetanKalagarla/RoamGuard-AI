import pytest,sqlite3
from engine import investigate,issue
from data import cases
@pytest.mark.parametrize('name,credit,status',[('Mixed charges',400000,'Partial waiver'),('Covered pack',400000,'Full waiver'),('Valid roaming',0,'No waiver'),('Border latching',400000,'Full waiver'),('Missing CDR',0,'Manual review'),('Pack boundary',0,'Manual review'),('First-time goodwill',120000,'Partial waiver')])
def test_cases(name,credit,status):
 c=cases()[name]; r=investigate(c['ticket'],c['mobile'],c['month'],c['travel'],c); assert (r['credit'],r['status'])==(credit,status)
def test_duplicate(tmp_path):
 c=cases()['Mixed charges']; r=investigate(c['ticket'],c['mobile'],c['month'],c['travel'],c); db=tmp_path/'db'; assert issue(r,c,db).startswith('RG-');
 with pytest.raises(sqlite3.IntegrityError): issue(r,c,db)
def test_identity():
 c=cases()['Mixed charges']; assert investigate(c['ticket'],'bad',c['month'],c['travel'],c)['status']=='Manual review'
def test_safe_credit(tmp_path):
 c=cases()['Missing CDR']; r=investigate(c['ticket'],c['mobile'],c['month'],c['travel'],c)
 with pytest.raises(ValueError): issue(r,c,tmp_path/'db')
