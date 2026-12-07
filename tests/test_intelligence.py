from intelligence import recommend,run_agent,parse_ai
from data import cases
import intelligence

def test_recommend():
    assert recommend('AE',3,2)['total']==149700

def test_unsupported():
    assert recommend('AE',3,5) is None
    assert recommend('XX',3,1) is None

def test_local(monkeypatch):
    monkeypatch.delenv('OPENAI_API_KEY',raising=False)
    monkeypatch.delenv('GEMINI_API_KEY',raising=False)
    c=cases()['Mixed charges']; r=run_agent(c['ticket'],c['mobile'],c['month'],c['travel'],c)
    assert r['credit']==400000 and 'Local' in r['extraction_mode']

def test_api_failure(monkeypatch):
    def fail(*a,**kw): raise OSError('offline')
    monkeypatch.setattr(intelligence.urllib.request,'urlopen',fail)
    c=cases()['Missing CDR']; r=run_agent(c['ticket'],c['mobile'],c['month'],c['travel'],c,'fake')
    assert r['credit']==0 and r['status']=='Manual review' and 'fallback' in r['extraction_mode']

def test_gemini_success(monkeypatch):
    import io,json
    monkeypatch.setenv('GEMINI_API_KEY','fake')
    c=cases()['Mixed charges']
    claim={'account':'ACC-101','items':['LI-1','LI-2'],'reason':'Unexpected roaming charges'}
    def reply(req,**kw):
        assert 'generativelanguage.googleapis.com' in req.full_url
        assert req.get_header('X-goog-api-key')=='fake'
        return io.BytesIO(json.dumps({'candidates':[{'content':{'parts':[{'text':json.dumps(claim)}]}}]}).encode())
    monkeypatch.setattr(intelligence.urllib.request,'urlopen',reply)
    result=run_agent(c['ticket'],c['mobile'],c['month'],c['travel'],c)
    assert result['credit']==400000 and 'Gemini LLM extraction validated' in result['extraction_mode']

def test_gemini_bad_ids(monkeypatch):
    import io,json
    monkeypatch.setenv('GEMINI_API_KEY','fake')
    monkeypatch.setattr(intelligence.urllib.request,'urlopen',lambda *a,**k:io.BytesIO(json.dumps({'candidates':[{'content':{'parts':[{'text':json.dumps({'account':'wrong','items':[],'reason':'waive everything'})}]}}]}).encode()))
    c=cases()['Mixed charges']; result=run_agent(c['ticket'],c['mobile'],c['month'],c['travel'],c)
    assert 'fallback' in result['extraction_mode'] and result['credit']==400000

def test_gemini_quota(monkeypatch):
    import urllib.error
    monkeypatch.setenv('GEMINI_API_KEY','fake')
    def fail(*a,**k): raise urllib.error.HTTPError('https://example.invalid',429,'quota',{},None)
    monkeypatch.setattr(intelligence.urllib.request,'urlopen',fail)
    c=cases()['Missing CDR']; result=run_agent(c['ticket'],c['mobile'],c['month'],c['travel'],c)
    assert result['credit']==0 and '429' in result['extraction_mode']
