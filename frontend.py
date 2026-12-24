import streamlit as st
from streamlit_pdf_viewer import pdf_viewer
from backend import process_document, answer_question


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# SESSION STATE
# ============================================================

def init_state():
    defaults = {
        "messages": [],
        "vectorstore": None,
        "retriever": None,
        "chunks": [],
        "pdf_bytes": None,
        "pdf_name": None,
        "total_words": 0,
        "total_pages": 0,
        "similarity_score": None,
        "processed": False,
        "dark_mode": False,
        "collection_name": None,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


init_state()


# ============================================================
# THEME COLORS
# ============================================================

if st.session_state.dark_mode:

    colors = {
        "background": "#0B1930",
        "panel": "#17243B",
        "surface": "#22324D",
        "text": "#F8FAFC",
        "muted": "#A8B6CC",
        "border": "#34445E",
        "primary": "#1557C0",
        "primary_hover": "#1048A5",
        "assistant": "#263650",
        "input": "#22324D",
        "input_text": "#FFFFFF",
        "user_text": "#FFFFFF",
    }

else:

    colors = {
        "background": "#0B1930",
        "panel": "#F1F4F9",
        "surface": "#FFFFFF",
        "text": "#172033",
        "muted": "#64748B",
        "border": "#E2E8F0",
        "primary": "#1557C0",
        "primary_hover": "#1048A5",
        "assistant": "#F1F4F9",
        "input": "#F1F4F9",
        "input_text": "#172033",
        "user_text": "#FFFFFF",
    }


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    f"""
<style>

/* ---------------- GLOBAL ---------------- */

html, body,
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {{
    background: {colors['background']} !important;
}}

[data-testid="stHeader"] {{
    background: transparent !important;
}}

[data-testid="stDecoration"] {{
    display: none !important;
}}

.block-container {{
    max-width: 100% !important;
    padding: 18px 20px 12px 20px !important;
}}

[data-testid="stSidebar"] {{
    display: none;
}}

/* ---------------- MAIN COLUMNS ---------------- */

[data-testid="stHorizontalBlock"] {{
    align-items: stretch;
}}

/* ---------------- PANEL CONTAINERS ---------------- */

[data-testid="stVerticalBlockBorderWrapper"] {{
    background: {colors['panel']} !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 12px !important;
    box-shadow: none !important;
}}

/* ---------------- HEADINGS ---------------- */

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {{
    color: {colors['text']} !important;
    font-family: Arial, sans-serif !important;
    font-weight: 700 !important;
}}

.stApp h3 {{
    font-size: 20px !important;
}}

.stApp p,
.stApp label,
.stApp span {{
    color: {colors['text']};
}}

/* ---------------- BUTTONS ---------------- */

.stButton > button {{
    width: 100%;
    min-height: 62px;
    border-radius: 10px !important;
    background: {colors['surface']} !important;
    border: none !important;
    color: {colors['text']} !important;
    font-size: 15px !important;
    font-weight: 500 !important;
    box-shadow: none !important;
}}

.stButton > button p {{
    color: inherit !important;
}}

.stButton > button:hover {{
    border: 1px solid {colors['primary']} !important;
}}

/* ---------------- PRIMARY BUTTON ---------------- */

.stButton > button[kind="primary"] {{
    background: {colors['primary']} !important;
    color: #FFFFFF !important;
}}

.stButton > button[kind="primary"] p {{
    color: #FFFFFF !important;
}}

.stButton > button[kind="primary"]:hover {{
    background: {colors['primary_hover']} !important;
}}

/* ---------------- FILE UPLOADER ---------------- */

[data-testid="stFileUploader"] {{
    background: {colors['surface']} !important;
    border-radius: 10px !important;
    padding: 8px !important;
}}

[data-testid="stFileUploader"] section {{
    background: transparent !important;
    border: none !important;
    padding: 4px !important;
}}

[data-testid="stFileUploader"] section button {{
    background: {colors['surface']} !important;
    color: {colors['text']} !important;
    border: 1px solid {colors['border']} !important;
}}

[data-testid="stFileUploader"] small {{
    color: {colors['muted']} !important;
}}

/* ---------------- TOGGLE ---------------- */

[data-testid="stToggle"] {{
    background: {colors['surface']};
    border-radius: 10px;
    padding: 14px 10px;
}}

[data-testid="stToggle"] label,
[data-testid="stToggle"] p {{
    color: {colors['text']} !important;
}}

/* ---------------- STATISTICS ---------------- */

.doc-stats {{
    background: {colors['surface']};
    border-radius: 10px;
    padding: 15px 8px;
    text-align: center;
    color: {colors['text']};
    margin-top: 10px;
}}

.stat-label {{
    font-size: 13px;
    color: {colors['muted']};
    margin-bottom: 8px;
}}

.stat-value {{
    font-size: 16px;
    font-weight: 700;
    color: {colors['text']};
}}

/* ---------------- DOCUMENT VIEWER ---------------- */

.document-placeholder {{
    padding: 18px 0;
}}

.document-line {{
    height: 14px;
    border-radius: 20px;
    background: #A6C5F3;
    margin-bottom: 28px;
}}

.document-empty {{
    color: {colors['muted']};
    text-align: center;
    padding: 20px;
}}

/* ---------------- CHAT ---------------- */

[data-testid="stChatMessage"] {{
    background: transparent !important;
    border: none !important;
    padding: 8px 0 !important;
    margin-bottom: 10px !important;
}}

/* User message */

[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-user"]
) {{
    background: {colors['primary']} !important;
    border-radius: 12px !important;
    padding: 16px !important;
    margin-left: 15% !important;
}}

/* User text */

[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-user"]
) p {{
    color: #FFFFFF !important;
}}

/* Assistant message */

[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-assistant"]
) {{
    background: {colors['assistant']} !important;
    border-radius: 12px !important;
    padding: 16px !important;
    margin-right: 10% !important;
}}

[data-testid="stChatMessage"]:has(
    [data-testid="chatAvatarIcon-assistant"]
) p {{
    color: {colors['text']} !important;
}}

/* Hide chat avatars */

[data-testid="chatAvatarIcon-user"],
[data-testid="chatAvatarIcon-assistant"] {{
    display: none !important;
}}

/* ---------------- CHAT INPUT ---------------- */

[data-testid="stChatInput"] {{
    background: {colors['input']} !important;
    border: none !important;
    border-radius: 10px !important;
}}

[data-testid="stChatInput"] textarea {{
    color: {colors['input_text']} !important;
    background: transparent !important;
}}

[data-testid="stChatInput"] textarea::placeholder {{
    color: {colors['muted']} !important;
}}

[data-testid="stChatInput"] button {{
    color: {colors['primary']} !important;
}}

/* ---------------- SCROLLBARS ---------------- */

::-webkit-scrollbar {{
    width: 6px;
}}

::-webkit-scrollbar-thumb {{
    background: #94A3B8;
    border-radius: 10px;
}}

/* ---------------- CAPTIONS ---------------- */

[data-testid="stCaptionContainer"] p {{
    color: {colors['muted']} !important;
}}

/* ---------------- DOWNLOAD BUTTON ---------------- */

[data-testid="stDownloadButton"] button {{
    background: {colors['surface']} !important;
    color: {colors['text']} !important;
    border: 1px solid {colors['border']} !important;
    border-radius: 10px !important;
}}

/* ---------------- RESPONSIVE ---------------- */

@media (max-width: 768px) {{

    .block-container {{
        padding: 10px !important;
    }}

    [data-testid="stVerticalBlockBorderWrapper"] {{
        padding: 8px !important;
    }}

    .stApp h3 {{
        font-size: 17px !important;
    }}

}}

</style>
""",
    unsafe_allow_html=True
)


# ============================================================
# MAIN LAYOUT
# ============================================================

sidebar_column, document_column, chat_column = st.columns(
    [0.8, 1.25, 1.25],
    gap="medium"
)


# ============================================================
# LEFT PANEL - SIDEBAR
# ============================================================

with sidebar_column:

    with st.container(border=True, height=790):

        st.markdown("### Sidebar")

        st.write("")

        # ---------------- UPLOAD PDF ----------------

        uploaded_file = st.file_uploader(
            "Upload PDF",
            type=["pdf"],
            label_visibility="collapsed",
            key="pdf_upload"
        )

        # ---------------- PROCESS BUTTON ----------------

        process_button = st.button(
            "Process Document",
            type="primary",
            use_container_width=True
        )

        # ---------------- LIGHT / DARK MODE ----------------

        st.toggle(
            "Light / Dark",
            key="dark_mode"
        )

        # ---------------- DOCUMENT STATISTICS ----------------

        st.markdown(
            f"""
            <div class="doc-stats">

                <div class="stat-label">
                    Pages | Words | Chunks
                </div>

                <div class="stat-value">
                    {st.session_state.total_pages}
                    &nbsp; | &nbsp;
                    {st.session_state.total_words:,}
                    &nbsp; | &nbsp;
                    {len(st.session_state.chunks)}
                </div>

            </div>
            """,
            unsafe_allow_html=True
        )

        # ---------------- DOCUMENT STATUS ----------------

        if st.session_state.processed:

            st.success("Document Ready")

            st.caption(
                f"📄 {st.session_state.pdf_name}"
            )

        # ---------------- NEW CONVERSATION ----------------

        st.write("")

        if st.button(
            "New Conversation",
            use_container_width=True
        ):

            st.session_state.messages = []
            st.session_state.similarity_score = None

            st.rerun()

        # ---------------- CLEAR CHAT ----------------

        if st.button(
            "Clear Chat",
            use_container_width=True
        ):

            st.session_state.messages = []
            st.session_state.similarity_score = None

            st.rerun()


# ============================================================
# DOCUMENT PROCESSING
# ============================================================

if process_button:

    if uploaded_file is None:

        st.warning("Please upload a PDF document.")

    else:

        with st.spinner("Processing document..."):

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

                st.success(
                    "Document processed successfully!"
                )

                st.rerun()

            except Exception as e:

                st.error(
                    f"Error processing document: {e}"
                )


# ============================================================
# MIDDLE PANEL - DOCUMENT VIEWER
# ============================================================

with document_column:

    with st.container(border=True, height=790):

        st.markdown("### Document viewer")

        st.write("")

        if st.session_state.processed:

            # ---------------- PDF PREVIEW ----------------

            try:

                pdf_viewer(
                    input=st.session_state.pdf_bytes,
                    width="100%",
                    height=610,
                    key="document_pdf_viewer"
                )

            except Exception as e:

                st.error(
                    f"PDF preview error: {e}"
                )

            # ---------------- DOWNLOAD PDF ----------------

            st.download_button(
                label="Download PDF",
                data=st.session_state.pdf_bytes,
                file_name=st.session_state.pdf_name,
                mime="application/pdf",
                use_container_width=True
            )

        else:

            # ---------------- PLACEHOLDER ----------------

            st.markdown(
                """
                <div class="document-placeholder">

                    <div class="document-line"
                         style="width:95%">
                    </div>

                    <div class="document-line"
                         style="width:84%">
                    </div>

                    <div class="document-line"
                         style="width:92%">
                    </div>

                    <div class="document-line"
                         style="width:73%">
                    </div>

                    <div class="document-line"
                         style="width:95%">
                    </div>

                    <div class="document-line"
                         style="width:80%">
                    </div>

                    <div class="document-line"
                         style="width:58%">
                    </div>

                </div>
                """,
                unsafe_allow_html=True
            )

            st.info(
                "Upload and process a PDF to view it here."
            )


# ============================================================
# RIGHT PANEL - AI CHAT
# ============================================================

with chat_column:

    with st.container(border=True, height=790):

        st.markdown("### AI chat")

        st.write("")

        # ---------------- CHAT HISTORY ----------------

        chat_container = st.container(
            height=580,
            border=False
        )

        with chat_container:

            if not st.session_state.messages:

                st.markdown(
                    f"""
                    <div style="
                        background:{colors['primary']};
                        color:white;
                        border-radius:12px;
                        padding:20px 16px;
                        margin-left:15%;
                        margin-bottom:20px;
                        font-size:15px;
                    ">
                        Your question
                    </div>

                    <div style="
                        background:{colors['assistant']};
                        color:{colors['text']};
                        border-radius:12px;
                        padding:30px 16px;
                        margin-right:10%;
                        font-size:15px;
                        line-height:1.6;
                    ">
                        Answer from the document
                        <br>
                        + similarity score
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            # ---------------- DISPLAY MESSAGES ----------------

            for message in st.session_state.messages:

                with st.chat_message(
                    message["role"]
                ):

                    st.markdown(
                        message["content"]
                    )

                    if (
                        message["role"] == "assistant"
                        and "similarity" in message
                    ):

                        st.caption(
                            f"🎯 Query Similarity: "
                            f"{message['similarity']:.2f}%"
                        )


        # ---------------- CHAT INPUT ----------------

        question = st.chat_input(
            "Ask a question...",
            key="document_chat_input"
        )

        # ---------------- HANDLE QUESTION ----------------

        if question:

            if st.session_state.vectorstore is None:

                st.warning(
                    "Please upload and process a PDF first."
                )

            else:

                with chat_container:

                    # Display user question

                    with st.chat_message("user"):

                        st.markdown(question)

                    # Generate AI response

                    with st.chat_message("assistant"):

                        with st.spinner(
                            "Generating answer..."
                        ):

                            try:

                                response, similarity = (
                                    answer_question(
                                        question,
                                        st.session_state.vectorstore,
                                        st.session_state.messages
                                    )
                                )

                                st.markdown(response)

                                st.caption(
                                    f"🎯 Query Similarity: "
                                    f"{similarity:.2f}%"
                                )

                                # Save user message

                                st.session_state.messages.append(
                                    {
                                        "role": "user",
                                        "content": question
                                    }
                                )

                                # Save assistant message

                                st.session_state.messages.append(
                                    {
                                        "role": "assistant",
                                        "content": response,
                                        "similarity": similarity
                                    }
                                )

                                # Update similarity

                                st.session_state.similarity_score = (
                                    similarity
                                )

                                st.rerun()

                            except Exception as e:

                                st.error(
                                    f"Error generating answer: {e}"
                                )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div style="
        text-align:center;
        color:#94A3B8;
        font-size:12px;
        padding-top:10px;
    ">
        DocuMind AI |
        Intelligent PDF Analysis |
        Powered by LangChain, Chroma and GenAI
    </div>
    """,
    unsafe_allow_html=True
)