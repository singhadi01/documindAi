import streamlit as st
from streamlit_pdf_viewer import pdf_viewer
from backend import process_document, answer_question

st.set_page_config(page_title='DocuMind AI', page_icon='📄', layout='wide', initial_sidebar_state='expanded')

def init_state():
    defaults = {
        'messages': [], 'vectorstore': None, 'retriever': None, 'chunks': [],
        'pdf_bytes': None, 'pdf_name': None, 'total_words': 0, 'total_pages': 0,
        'similarity_score': None, 'processed': False, 'dark_mode': False,
        'collection_name': None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

init_state()

if st.session_state.dark_mode:
    colors = dict(background='#0B1120', sidebar='#111827', surface='#172238', surface2='#1E2C46', text='#F1F5F9', muted='#A6B4C8', border='#34445E', accent='#818CF8', accent2='#22D3EE', input='#172238', placeholder='#94A3B8')
else:
    colors = dict(background='#F3F6FC', sidebar='#FFFFFF', surface='#FFFFFF', surface2='#F0F4FF', text='#172033', muted='#64748B', border='#DFE6F0', accent='#4F46E5', accent2='#0891B2', input='#FFFFFF', placeholder='#64748B')

st.markdown(f'''<style>
html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {{background-color:{colors['background']}!important;color:{colors['text']}!important}}
[data-testid="stHeader"] {{background-color:{colors['background']}!important;box-shadow:none!important;height:3rem!important}}
[data-testid="stToolbar"] {{background:transparent!important}}
[data-testid="stHeader"] button {{color:{colors['text']}!important}}
[data-testid="stDecoration"] {{display:none!important}}
.block-container {{padding-top:4.5rem!important;padding-bottom:2rem!important;max-width:100%!important}}
.stApp h1,.stApp h2,.stApp h3,.stApp h4,.stApp h5,.stApp h6,.stApp p,.stApp label,.stApp li,[data-testid="stMarkdownContainer"] {{color:{colors['text']}}}
[data-testid="stCaptionContainer"],[data-testid="stCaptionContainer"] p,[data-testid="stCaptionContainer"] span {{color:{colors['muted']}!important}}
[data-testid="stSidebar"],[data-testid="stSidebar"]>div {{background-color:{colors['sidebar']}!important}}
[data-testid="stSidebar"] {{border-right:1px solid {colors['border']}}}
[data-testid="stSidebar"] p,[data-testid="stSidebar"] span,[data-testid="stSidebar"] label,[data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3,[data-testid="stSidebarCollapsedControl"] {{color:{colors['text']}!important}}
[data-testid="stToggle"] label,[data-testid="stToggle"] span,[data-testid="stToggle"] p {{color:{colors['text']}!important}}
.st-key-kpi_dashboard {{position:sticky;top:3.5rem;z-index:20;background-color:{colors['background']};padding:12px 0;border-bottom:1px solid {colors['border']}}}
[data-testid="stMetric"] {{background-color:{colors['surface']};padding:16px;border-radius:14px;border:1px solid {colors['border']};min-height:115px}}
[data-testid="stMetricLabel"],[data-testid="stMetricLabel"] p {{color:{colors['muted']}!important;font-size:13px}}
[data-testid="stMetricValue"],[data-testid="stMetricValue"] div {{color:{colors['accent']}!important;font-weight:700}}
[data-testid="stVerticalBlockBorderWrapper"] {{border-color:{colors['border']}!important;border-radius:16px}}
[data-testid="stChatMessage"] {{background-color:{colors['surface2']};border:1px solid {colors['border']};border-radius:15px;padding:12px;margin-bottom:10px}}
[data-testid="stChatMessage"] p,[data-testid="stChatMessage"] span,[data-testid="stChatMessage"] li {{color:{colors['text']}!important}}
[data-testid="stChatInput"] {{background-color:{colors['input']}!important;border:1px solid {colors['border']}!important;border-radius:14px}}
[data-testid="stChatInput"] textarea {{background-color:{colors['input']}!important;color:{colors['text']}!important;caret-color:{colors['accent']}!important}}
[data-testid="stChatInput"] textarea::placeholder {{color:{colors['placeholder']}!important;opacity:1}}
[data-testid="stChatInput"] button {{color:{colors['accent']}!important}}
.stApp button[kind="primary"] {{background-color:#6366F1!important;border-color:#6366F1!important;color:white!important;border-radius:10px}}
.stApp button[kind="primary"] p {{color:white!important}}
.stApp button[kind="primary"]:hover {{background-color:#4F46E5!important}}
.stApp button[kind="secondary"],[data-testid="stDownloadButton"] button {{background-color:{colors['surface']}!important;color:{colors['text']}!important;border:1px solid {colors['border']}!important;border-radius:10px}}
.stApp button[kind="secondary"] p,[data-testid="stDownloadButton"] button p {{color:{colors['text']}!important}}
[data-testid="stFileUploader"],[data-testid="stFileUploader"] section {{background-color:{colors['surface']}!important;color:{colors['text']}!important;border-color:{colors['border']}!important}}
[data-testid="stFileUploader"] p,[data-testid="stFileUploader"] span,[data-testid="stFileUploader"] small {{color:{colors['text']}!important}}
[data-testid="stProgressBar"]>div>div {{background-color:{colors['accent2']}}}
.stApp pre {{background-color:{colors['surface2']}!important;color:{colors['text']}!important;border-radius:10px}}
.stApp code {{color:{colors['accent2']}}}
.stApp pre code {{color:{colors['text']}!important}}
.stApp hr {{border-color:{colors['border']}!important}}
@media(max-width:768px) {{.block-container {{padding-top:4rem!important;padding-left:1rem!important;padding-right:1rem!important}}.st-key-kpi_dashboard {{position:relative;top:0;z-index:1}}[data-testid="stMetric"] {{min-height:95px;padding:10px}}}}
</style>''', unsafe_allow_html=True)

header_left, header_right = st.columns([4, 2], vertical_alignment='center')
with header_left:
    st.markdown('## ✦ DocuMind AI')
    st.caption('Intelligent Document Analysis Workspace')
with header_right:
    st.toggle('🌙 Dark Mode', key='dark_mode')

with st.sidebar:
    st.markdown('## 📄 Workspace')
    st.caption('Manage your document and conversation')
    st.divider()
    st.subheader('📂 Upload Document')
    uploaded_file = st.file_uploader('Choose your PDF', type=['pdf'])
    upload_button = st.button('📤 Process Document', use_container_width=True, type='primary')
    st.divider()
    st.subheader('📁 Current Document')
    if st.session_state.processed:
        st.success(st.session_state.pdf_name)
        st.caption('Status: Document ready')
    else:
        st.info('No document uploaded')
    st.divider()
    st.subheader('💬 Conversation')
    if st.button('➕ New Conversation', use_container_width=True):
        st.session_state.messages = []
        st.session_state.similarity_score = None
        st.rerun()
    if st.button('🗑️ Clear Chat History', use_container_width=True):
        st.session_state.messages = []
        st.session_state.similarity_score = None
        st.rerun()
    st.divider()
    st.caption('Powered by LangChain + Chroma')

if upload_button:
    if uploaded_file is None:
        st.warning('Please upload a PDF document.')
    else:
        with st.spinner('Processing document...'):
            try:
                pdf_bytes = uploaded_file.getvalue()
                result = process_document(pdf_bytes)
                for key, value in result.items():
                    st.session_state[key] = value
                st.session_state.pdf_bytes = pdf_bytes
                st.session_state.pdf_name = uploaded_file.name
                st.session_state.messages = []
                st.session_state.similarity_score = None
                st.session_state.processed = True
                st.success('Document processed successfully!')
                st.rerun()
            except Exception as e:
                st.error(f'Error processing document: {e}')

with st.container(key='kpi_dashboard'):
    k1, k2, k3, k4, k5 = st.columns(5)
    with k1:
        st.metric('📝 Words', f'{st.session_state.total_words:,}')
    with k2:
        st.metric('🧩 Chunks', len(st.session_state.chunks))
    with k3:
        st.metric('📑 Pages', st.session_state.total_pages)
    with k4:
        st.metric('💬 Questions', sum(m['role'] == 'user' for m in st.session_state.messages))
    # with k5:
    #     similarity = st.session_state.similarity_score
    #     st.metric('🎯 Similarity', f'{similarity:.2f}%' if similarity is not None else 'N/A')
st.divider()

document_column, chat_column = st.columns([1.05, 1], gap='medium')
with document_column:
    with st.container(border=True):
        st.subheader('📄 Document Preview')
        if st.session_state.processed:
            st.caption(f'📁 {st.session_state.pdf_name}')
            try:
                pdf_viewer(input=st.session_state.pdf_bytes, width='100%', height=650, key='document_pdf_viewer')
            except Exception as e:
                st.error(f'PDF preview error: {e}')
            st.caption(f'📑 Total Pages: {st.session_state.total_pages}')
            st.download_button('Download Document', data=st.session_state.pdf_bytes,
                               file_name=st.session_state.pdf_name, mime='application/pdf', use_container_width=True)
        else:
            st.info('Upload a PDF document from the sidebar to preview it here.')

with chat_column:
    with st.container(border=True):
        st.subheader('AI Document Assistant')
        st.caption('Ask questions and explore your document')
        st.divider()
        chat_container = st.container(height=570)
        with chat_container:
            if not st.session_state.messages:
                with st.chat_message('assistant'):
                    st.markdown('### 👋 Welcome to DocuMind AI!\n\nUpload your document and ask me anything.')
            for message in st.session_state.messages:
                with st.chat_message(message['role']):
                    st.markdown(message['content'])
                    if message['role'] == 'assistant' and 'similarity' in message:
                        st.caption(f"🎯 Query Similarity: {message['similarity']:.2f}%")
        question = st.chat_input('Ask anything about your document...')
        if question:
            if st.session_state.vectorstore is None:
                st.warning('Please upload a PDF first.')
            else:
                with chat_container:
                    with st.chat_message('user'):
                        st.markdown(question)
                    with st.chat_message('assistant'):
                        with st.spinner('Generating answer...'):
                            try:
                                response, similarity = answer_question(
                                    question, st.session_state.vectorstore, st.session_state.messages
                                )
                                st.markdown(response)
                                st.caption(f'Query Similarity: {similarity:.2f}%')
                                st.session_state.messages.append({'role': 'user', 'content': question})
                                st.session_state.messages.append({'role': 'assistant', 'content': response, 'similarity': similarity})
                                st.session_state.similarity_score = similarity
                                st.rerun()
                            except Exception as e:
                                st.error(f'Error generating answer: {e}')
st.divider()
st.caption('DocuMind AI | Intelligent PDF Analysis | Powered by LangChain, Chroma and GenAI')
