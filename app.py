import streamlit as st
import sqlite3,tempfile,os,json
from engine import issue,money,POLICY
from intelligence import run_agent,recommend,PACKS,provider
from data import cases
from workflow import investigate_customer, resolve
st.set_page_config(page_title='RoamGuard AI | Operations',page_icon='🛡️',layout='wide')
st.markdown('''<style>
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3, [data-testid="stSidebar"] [data-testid="stCaptionContainer"], [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {color:#C9D9EB!important} [data-testid="stSidebar"] [data-baseweb="select"] * {color:#1F2937!important} [data-testid="stMainBlockContainer"]{padding-top:5rem} .stApp {background:#F7F9FC} [data-testid="stSidebar"]{background:#0B1F3A} [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p, [data-testid="stSidebar"] label {color:#DDEAF5} [data-testid="stSidebar"] input {color:#1F2937} .hero{background:linear-gradient(112deg,#0B1F3A,#233B8E);padding:30px;border-radius:20px;border-left:7px solid #17C3B2;margin-bottom:24px;color:white}.hero h1{color:white;margin:0;font-size:42px}.hero p{color:#C8E9E8;margin-bottom:0}.hero small{color:#17C3B2;letter-spacing:2px;font-weight:700} [data-testid="stMetric"]{background:#FFFFFF;border:1px solid #DCE3EF;border-radius:14px;padding:16px;border-top:3px solid #17C3B2} .section{font-size:12px;color:#233B8E;font-weight:700;letter-spacing:1.6px;text-transform:uppercase;margin:15px 0} .bar{display:flex;height:14px;border-radius:8px;overflow:hidden;background:#DCE3EF;margin:8px 0 18px} 
</style>''',unsafe_allow_html=True)
st.markdown('<div class="hero"><small>ROAMGUARD / OPERATIONS INTELLIGENCE</small><h1>RoamGuard AI</h1><p>Investigate with evidence. Resolve with confidence.</p></div>',unsafe_allow_html=True)
all_cases=cases()
with st.sidebar:
    st.markdown('### 🛡️ Support console')
    st.caption('V3.1 · Synthetic environment')
    page=st.radio('Workspace',['Investigation','Case history','Policy & safeguards','Roaming advisor'])
    name=st.selectbox('Load demo case',list(all_cases))
    ai_name, ai_key = provider()
    st.caption('AI: '+ai_name+' configured (not yet verified)' if ai_key else 'AI: local extraction')
    st.caption('No real billing or network actions occur.')
c=all_cases[name]
if 'db' not in st.session_state: st.session_state.db=os.path.join(tempfile.mkdtemp(),'credits.db')
if 'history' not in st.session_state: st.session_state.history=[]

def advisor(prefix):
    st.subheader('Preventive roaming advisor')
    st.caption('Fictional plan catalog. Confirm destination, trip length and data needs.')
    a,b,d=st.columns(3)
    country=a.selectbox('Destination',list(PACKS),format_func=lambda k:PACKS[k][0],key=prefix+'dest')
    days=b.number_input('Travel days',1,30,3,key=prefix+'days')
    usage=d.number_input('GB per day',0.5,10.0,1.0,0.5,key=prefix+'usage')
    plan=recommend(country,days,usage)
    if not plan: st.warning('No suitable plan in demo catalog. Refer to support.'); return
    st.markdown('#### '+plan['name']); a,b,d=st.columns(3); a.metric('Daily price',money(plan['daily'])); b.metric('Data per day',str(plan['allowance'])+' GB'); d.metric('Total',money(plan['total']))
    consent=st.checkbox('Subscriber explicitly consents to simulated activation',key=prefix+'consent')
    if st.button('Record mock activation',disabled=not consent,key=prefix+'activate'):
        st.session_state.history.append({'Case':'Pack activation','Decision':plan['name'],'Credit':'—','Details':plan['destination']+' / '+str(days)+' days'}); st.success('Simulated activation recorded. No real service changed.')

if page=='Policy & safeguards':
    st.subheader('Policy control center'); st.caption('Fictional policy, not a real carrier tariff.')
    st.table([{'Rule':k.title(),'Credit':str(v)+'%'} for k,v in POLICY.items()]); st.info('Missing evidence, conflicting records and unsplit boundary sessions are escalated. Duplicate credit transactions are blocked. AI cannot set credit values.')
elif page=='Case history':
    st.subheader('Session audit history'); st.caption('Isolated to this browser session; not a production ledger.')
    if st.session_state.history: st.dataframe(st.session_state.history,width='stretch',hide_index=True)
    else: st.info('No investigations in this session yet.')
elif page=='Roaming advisor': advisor('standalone')
else:
    st.markdown('<div class="section">01 / Intake & verification</div>',unsafe_allow_html=True)
    with st.form('investigate-'+name):
        ticket=st.text_area('Customer complaint',c['ticket'],height=100); a,b=st.columns(2); mobile=a.text_input('Mobile number',c['mobile']); month=b.text_input('Bill month (YYYY-MM)',c['month']); travel=st.date_input('Customer stated travel dates',c['travel']); go=st.form_submit_button('Run investigation',type='primary',width='stretch')
    if go:
        if len(travel)!=2: st.error('Select both travel dates.'); st.session_state.result=None
        else:
            with st.spinner('Reconciling subscriber and network evidence…'):
                r, verified_case=investigate_customer(ticket,mobile,month,travel)
                resolution=resolve(r,verified_case,st.session_state.db)
            st.session_state.verified_case=verified_case
            st.session_state.resolution=resolution
            st.session_state.result=r; st.session_state.case=name; st.session_state.voucher=None
            st.session_state.history.append({'Case':name,'Decision':r['status'],'Credit':money(r['credit']),'Details':r['reason']})
    if st.session_state.get('case')==name and st.session_state.get('result'):
        r=st.session_state.result
        verified_case=st.session_state.verified_case
        resolution=st.session_state.resolution
        st.markdown('<div class="section">02 / Investigation outcome</div>',unsafe_allow_html=True)
        if r['status']=='Manual review': st.warning('Manual review required · '+r['reason']); st.caption('Amounts below are not evaluated; no credit authorized.')
        else: st.success(r['status']+' · '+r['reason'])
        a,b,d,e=st.columns(4); a.metric('Disputed charges',money(r['total']) if r['rows'] else 'Not verified'); b.metric('Eligible credit',money(r['credit'])); d.metric('Remaining charges',money(r['total']-r['credit']) if r['rows'] else 'Not verified'); ratio=100*r['credit']/r['total'] if r['total'] else 0; e.metric('Waiver rate',f'{ratio:.1f}%' if r['rows'] else '—')
        if r['rows']: st.markdown(f'<div class="bar"><div style="width:{ratio}%;background:#17C3B2"></div><div style="flex:1;background:#233B8E"></div></div>',unsafe_allow_html=True); st.caption('Teal: eligible credit · Indigo: retained charges')
        tabs=st.tabs(['Evidence explorer','Agent trace','Credit & resolution','Prevention'])
        with tabs[0]:
            a,b=st.columns(2); a.markdown('**Account**'); a.write(r['claim']['account'] or 'Unverified'); b.markdown('**Disputed items**'); b.write(', '.join(r['claim']['items']) or 'Unverified'); st.markdown('**Claim reason**'); st.text(r['claim']['reason']);
            if r['rows']:
                st.dataframe([{'Line':x['item'],'Start (UTC)':x['start'],'End (UTC)':x['end'],'Tower':x['tower'],'Country':x['country'],'Policy':x['rule'],'Charge':money(x['charge']),'Credit':money(x['credit'])} for x in r['rows']],hide_index=True,width='stretch')
                st.markdown('#### Network evidence timeline')
                for x in sorted(r['rows'],key=lambda x:x['start']):
                    with st.container(border=True): st.write(x['start']+' → '+x['end']); st.write(x['tower']+' · '+x['country']+' · '+x['rule'].title()); st.caption('Credit: '+money(x['credit']))
            if verified_case:
                with st.expander('Source activation and pack records'): st.write(verified_case['activation']); st.dataframe(verified_case['packs'],width='stretch')
            if r['rows']:
                st.markdown('#### Billing reconciliation (INR)')
                st.bar_chart([{'Category':'Disputed','INR':r['total']/100},{'Category':'Eligible credit','INR':r['credit']/100},{'Category':'Retained','INR':(r['total']-r['credit'])/100}],x='Category',y='INR',color='#17C3B2')
            st.download_button('Download investigation report (JSON)',json.dumps({'investigation':r,'resolution':resolution},indent=2),'investigation.json')
            report='ROAMGUARD AI — SYNTHETIC INVESTIGATION\n'+r['status']+' | '+r['reason']+'\n'+ 'Account: '+r['claim']['account']+'\n'+'Eligible credit: '+money(r['credit'])+'\n'+resolution['email']
            st.download_button('Download human-readable report',report,'investigation.txt')
        with tabs[1]:
            for i,x in enumerate(r['trace'],1): st.write(f'{i:02d} · {x}')
            st.caption('Financial calculations are deterministic. Extraction mode: '+r['extraction_mode'])
        with tabs[2]:
            if resolution['status'] != 'Mock notification queued': st.warning(resolution['status']+' · No success notification issued.')
            else:
                if resolution['voucher']: st.success('Mock voucher '+resolution['voucher'])
                else: st.info('No credit due under the fictional policy.')
                st.text_area('SMS outbox (simulated)',resolution['sms'])
                st.text_area('Email outbox (simulated)',resolution['email'],height=220)
                st.caption('Mock notification queued locally; no real messages sent.')
        with tabs[3]: advisor('case')
