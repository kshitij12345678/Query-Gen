import streamlit as st
from sql_agent.agent import GeminiSQLAgent
from sql_agent.scoring import ScoringUtils
from sql_agent.semantic import SemanticUtils
from sql_agent.database import VideoDatabase
import os
import base64

# Set page config for Apple-style look
st.set_page_config(page_title="Query Gen", page_icon="🔎", layout="wide")



# Apple-inspired sleek, glassmorphic chatbot UI
st.markdown("""
<style>
body {
    font-family: 'SF Pro Display', 'Segoe UI', Arial, sans-serif;
    background: linear-gradient(120deg, #f5f6fa 0%, #e3e6ee 100%);
}
.apple-header {
    font-size: 3.2em;
    font-weight: 800;
    color: #1d1d1f;
    margin-top: 2em;
    margin-bottom: 0.5em;
    text-align: center;
    letter-spacing: -2px;
    text-shadow: 0 2px 24px #e3e6ee;
}
.apple-sub {
    font-size: 1.3em;
    color: #86868b;
    text-align: center;
    margin-bottom: 2em;
}
.glassbox {
    background: rgba(255,255,255,0.7);
    border-radius: 32px;
    padding: 2.5em 2em 2em 2em;
    margin: 2em auto;
    max-width: 700px;
    box-shadow: 0 8px 32px rgba(60,60,60,0.08);
    backdrop-filter: blur(12px);
}
.chatinput {
    background: #f5f6fa;
    border-radius: 16px;
    padding: 1.2em;
    margin-bottom: 1.2em;
    font-size: 1.15em;
    border: none;
    width: 100%;
    box-shadow: 0 2px 8px #e3e6ee;
}
.chatbtn {
    background: linear-gradient(90deg, #0071e3 0%, #34c759 100%);
    color: #fff;
    font-weight: 700;
    border: none;
    border-radius: 10px;
    padding: 0.8em 2.2em;
    font-size: 1.15em;
    cursor: pointer;
    margin-top: 1em;
    box-shadow: 0 2px 8px #e3e6ee;
}
.chatbtn:hover {
    background: linear-gradient(90deg, #34c759 0%, #0071e3 100%);
}
.chatbubble {
    background: rgba(245,246,250,0.95);
    border-radius: 18px;
    padding: 1.1em 1.7em;
    margin: 1.2em 0;
    box-shadow: 0 2px 8px #e3e6ee;
    font-size: 1.13em;
    color: #222;
}
.chatbubble.user {
    background: #e3e6ee;
    color: #0071e3;
    text-align: right;
}
.chatbubble.agent {
    background: #fff;
    color: #1d1d1f;
    text-align: left;
}
.sidebar .feature {
    background: rgba(255,255,255,0.7);
    border-radius: 14px;
    padding: 1em 1.2em;
    margin-bottom: 1em;
    font-size: 1em;
    color: #222;
    box-shadow: 0 2px 8px #e3e6ee;
}
.sidebar-title {
    font-size: 1.3em;
    font-weight: 700;
    color: #0071e3;
    margin-bottom: 1em;
    text-align: left;
}
</style>
""", unsafe_allow_html=True)




# (Sidebar removed)






# Adaptive framing and header (no forced full-page height/width)
st.markdown('''
<div style="background:linear-gradient(120deg, #f5f6fa 0%, #e3e6ee 100%);padding-top:2em;padding-bottom:2em;">
    <div style="background:rgba(255,255,255,0.85);border-radius:32px;box-shadow:0 8px 32px rgba(60,60,60,0.08);backdrop-filter:blur(12px);padding:2.5em 2em 2em 2em;text-align:center;margin:0 auto;width:90%;max-width:700px;">
        <div class="main-header" style="font-size:3.2em;font-weight:800;color:#1d1d1f;letter-spacing:-2px;text-shadow:0 2px 24px #e3e6ee;">Query Gen</div>
    </div>
</div>
''', unsafe_allow_html=True)







# Chatbot input area (glassmorphic, styled search bar)
st.markdown('''
<div class="glassbox" style="display:flex;flex-direction:column;align-items:center;">
  <input id="chat_input_box" name="chat_input_box" type="text" placeholder="Type your video search query..." style="width:90%;max-width:500px;padding:1.2em 1.5em;font-size:1.15em;border-radius:16px;border:none;box-shadow:0 2px 8px #e3e6ee;margin-bottom:1.2em;background:#f5f6fa;outline:none;" />
</div>
''', unsafe_allow_html=True)
query = st.text_input("", value="", key="chat_input")

# Sidebar for previous chats
import streamlit as st
if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []
with st.sidebar:
    st.markdown("<h3 style='margin-top:2em;'>Previous Chats</h3>", unsafe_allow_html=True)
    if st.session_state["chat_history"]:
        for i, chat in enumerate(st.session_state["chat_history"]):
            st.markdown(f'<div style="margin-bottom:1em;padding:1em;border-radius:12px;background:#f5f6fa;box-shadow:0 2px 8px #e3e6ee;">'
                        f'<b>Query {i+1}:</b> {chat["query"]}<br>'
                        f'<b>Enhanced:</b> {chat["enhanced_query"]}'
                        '</div>', unsafe_allow_html=True)

# Read Gemini API key and prompt tuning from environment
api_key = os.getenv("GEMINI_API_KEY")
prompt_tuning = os.getenv("PROMPT_TUNING")

# If API key is missing, show only the search bar and stop further UI
if not api_key:
    st.stop()

# Initialize agent and database
agent = GeminiSQLAgent(gemini_api_key=api_key)
db = VideoDatabase()
scoring = ScoringUtils(db_path=agent.db_path)
semantic = SemanticUtils()

# Session state for chat history
if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []



if st.button("Send", key="search_btn"):
    try:
        enhanced_query = agent.enhance_query(query, prompt_tuning=prompt_tuning if prompt_tuning else None)
        schema, field_values = db.get_schema_and_field_values()
        sql_query = agent.generate_sql_query(query, enhanced_query, schema, field_values, prompt_tuning=prompt_tuning if prompt_tuning else None)
        candidates = agent.execute_sql_query(sql_query)
        query_terms = enhanced_query.lower().split()
        bm25_scores = scoring.compute_multi_field_scores(enhanced_query, query_terms, candidates)
        bm25_scores_norm = scoring.soft_max_normalize(bm25_scores)
        candidate_texts = [c[1] for c in candidates]
        semantic_scores = semantic.compute_semantic_similarity(enhanced_query, candidate_texts)
        semantic_scores_norm = scoring.soft_max_normalize(semantic_scores)
        hybrid_scores = 0.4 * bm25_scores_norm + 0.6 * semantic_scores_norm
        score_mapping = {str(c[0]): float(hybrid_scores[i]) for i, c in enumerate(candidates)}
        sorted_items = sorted(score_mapping.items(), key=lambda x: x[1], reverse=True)
        # Save to chat history
        st.session_state["chat_history"].append({
            "query": query,
            "enhanced_query": enhanced_query,
            "results": [(video_id, score) for video_id, score in sorted_items[:10]]
        })
    except Exception:
        pass




# Sleek glassmorphic chatbot UI with spicy button
st.markdown("""
<style>
body {
    font-family: 'SF Pro Display', 'Segoe UI', Arial, sans-serif;
    background: linear-gradient(120deg, #f5f6fa 0%, #e3e6ee 100%);
}
.main-header {
    font-size: 3.2em;
    font-weight: 800;
    color: #1d1d1f;
    margin-top: 2em;
    margin-bottom: 0.5em;
    text-align: center;
    letter-spacing: -2px;
    text-shadow: 0 2px 24px #e3e6ee;
}
.main-sub {
    font-size: 1.3em;
    color: #86868b;
    text-align: center;
    margin-bottom: 2em;
}
.glassbox {
    background: rgba(255,255,255,0.7);
    border-radius: 32px;
    padding: 2.5em 2em 2em 2em;
    margin: 2em auto;
    max-width: 700px;
    box-shadow: 0 8px 32px rgba(60,60,60,0.08);
    backdrop-filter: blur(12px);
}
.chatinput {
    background: #f5f6fa;
    border-radius: 16px;
    padding: 1.2em;
    margin-bottom: 1.2em;
    font-size: 1.15em;
    border: none;
    width: 100%;
    box-shadow: 0 2px 8px #e3e6ee;
}
.chatbtn {
    background: linear-gradient(90deg, #ff512f 0%, #dd2476 100%);
    color: #fff;
    font-weight: 900;
    border: none;
    border-radius: 14px;
    padding: 1em 2.5em;
    font-size: 1.2em;
    cursor: pointer;
    margin-top: 1em;
    box-shadow: 0 4px 16px #dd2476;
    transition: all 0.2s;
    letter-spacing: 1px;
}
.chatbtn:hover {
    background: linear-gradient(90deg, #dd2476 0%, #ff512f 100%);
    transform: scale(1.05);
    box-shadow: 0 8px 32px #ff512f;
}
.chatbubble {
    background: rgba(245,246,250,0.95);
    border-radius: 18px;
    padding: 1.1em 1.7em;
    margin: 1.2em 0;
    box-shadow: 0 2px 8px #e3e6ee;
    font-size: 1.13em;
    color: #222;
}
.chatbubble.user {
    background: #e3e6ee;
    color: #ff512f;
    text-align: right;
}
.chatbubble.agent {
    background: #fff;
    color: #1d1d1f;
    text-align: left;
}
</style>
""", unsafe_allow_html=True)
