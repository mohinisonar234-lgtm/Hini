# app.py
import streamlit as st

st.set_page_config(
    page_title="Mahindra University",
    page_icon="🎓",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #f8f9fa;
}
.hero {
    padding: 60px 30px;
    text-align: center;
    background: linear-gradient(135deg, #8B0000, #C00000);
    border-radius: 20px;
    color: white;
}
.hero h1 {
    font-size: 52px;
    font-weight: 800;
}
.hero p {
    font-size: 22px;
}
.card {
    background-color: white;
    padding: 25px;
    border-radius: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>Hello World!</h1>
    <p>Welcome to Mahindra University</p>
    <p>Rise. Learn. Innovate.</p>
</div>
""", unsafe_allow_html=True)

st.write("")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
        <h3>🎓 Learning</h3>
        <p>Empowering students through quality education and innovation.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <h3>💡 Research</h3>
        <p>Building ideas that create meaningful impact in society.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <h3>🌍 Future Ready</h3>
        <p>Preparing students for leadership, technology, and global challenges.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.success("Welcome to your first Streamlit landing page for Mahindra University!")
