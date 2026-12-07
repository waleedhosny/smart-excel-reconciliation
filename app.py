import streamlit as st
import pandas as pd
from io import BytesIO
from reconciliation import reconcile
st.set_page_config(page_title='Smart Excel Reconciliation',layout='wide')
ar=st.sidebar.radio('Language / اللغة',['English','العربية'])=='العربية'
def t(en,arabic): return arabic if ar else en
st.title(t('Smart Excel Reconciliation','المطابقة المالية الذكية'))
st.caption(t('Exact matching by reference, currency and amount. Duplicate keys require manual review.','مطابقة دقيقة بالمرجع والعملة والمبلغ. التكرارات تتطلب مراجعة يدوية.'))
a=st.file_uploader(t('Ledger','دفتر الحسابات'),type=['xlsx','csv'],key='a')
b=st.file_uploader(t('Statement','كشف الحساب'),type=['xlsx','csv'],key='b')
def read(f):
    return pd.read_csv(f,dtype=str) if f.name.endswith('.csv') else pd.read_excel(f,dtype=str)
if a and b:
    try:
        frames=[]
        for f in (a,b):
            df=read(f)
            st.write(f.name)
            cols=[st.selectbox(t(en,arabic),df.columns,key=f'{len(frames)}-{en}') for en,arabic in [('Reference','المرجع'),('Currency','العملة'),('Amount','المبلغ')]]
            if len(set(cols))!=3: raise ValueError('Select three distinct columns')
            frames.append(df[cols].set_axis(['reference','currency','amount'],axis=1))
        if st.button(t('Reconcile','تنفيذ المطابقة')):
            results=reconcile(*frames)
            buf=BytesIO()
            with pd.ExcelWriter(buf,engine='openpyxl') as writer:
                for name,result in zip(['Ledger','Statement'],results):
                    st.subheader(name); st.dataframe(result); st.write(result.status.value_counts())
                    safe=result.copy()
                    for col in safe.columns:
                        safe[col]=safe[col].map(lambda x: "'"+x if isinstance(x,str) and x.startswith(('=','+','-','@')) else x)
                    safe.to_excel(writer,sheet_name=name,index=False)
            st.download_button(t('Download Excel','تنزيل Excel'),buf.getvalue(),'reconciliation.xlsx')
    except Exception as e: st.error(str(e))
