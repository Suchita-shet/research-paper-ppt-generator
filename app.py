"""
Research Paper PPT Generator - Main Streamlit Application
Converts research papers into presentation slides using AI analysis.
"""

import streamlit as st
import os
from dotenv import load_dotenv
from datetime import datetime

from pdf_extractor import extract_text_from_pdf_with_limit
from ai_analyzer import PaperAnalyzer
from ppt_generator import generate_presentation_from_analysis

# Load environment variables
load_dotenv()

# Configure Streamlit page with custom theme
st.set_page_config(
    page_title="Research Paper PPT Generator",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern styling
st.markdown("""
    <style>
    /* Main container styling */
    .main {
        padding: 2rem 0;
    }
    
    /* Header styling */
    h1 {
        color: #1f4e79;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
        font-weight: 700;
    }
    
    h2 {
        color: #1f4e79;
        font-size: 1.8rem;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
        border-bottom: 3px solid #c00000;
        padding-bottom: 0.5rem;
    }
    
    /* Card styling */
    .card {
        background-color: #f8f9fa;
        border-left: 4px solid #1f4e79;
        padding: 1.5rem;
        border-radius: 8px;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    
    /* Success message styling */
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        padding: 1rem;
        border-radius: 6px;
        margin: 1rem 0;
    }
    
    /* Section container */
    .section-container {
        background: white;
        padding: 2rem;
        border-radius: 10px;
        margin: 1.5rem 0;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
    }
    
    /* Sidebar styling */
    .sidebar-box {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Header section
col1, col2 = st.columns([3, 1])
with col1:
    st.markdown("# 📄 Research Paper PPT Generator")
    st.markdown("*Transform your research papers into stunning presentations in minutes*")
with col2:
    st.markdown("")
    st.markdown("")
    st.info("🚀 v1.0.0")

st.markdown("---")

# Initialize session state for progress tracking
if 'progress_stage' not in st.session_state:
    st.session_state.progress_stage = 0


def main():
    """Main application logic."""
    
    # Sidebar configuration
    with st.sidebar:
        st.markdown("## ⚙️ Configuration")
        
        # API Key section
        with st.container():
            st.markdown("### 🔑 API Setup")
            gemini_api_key = st.text_input(
                "Gemini API Key",
                type="password",
                help="Get your free API key from Google AI Studio"
            )
            if st.button("ℹ️ Get API Key", key="api_key_button"):
                st.info("Visit https://aistudio.google.com/app/apikey to create a free API key")
        
        st.divider()
        
        # Demo Mode section
        with st.container():
            st.markdown("### 🎯 Mode Selection")
            demo_mode = st.toggle(
                "Demo Mode",
                value=False,
                help="Enable to use sample analysis without Gemini API (perfect for testing)"
            )
            if demo_mode:
                st.info("✅ Demo Mode Active - Using sample analysis data")
        
        st.divider()
        
        # Settings section
        with st.container():
            st.markdown("### ⚡ Processing Settings")
            
            col1, col2 = st.columns(2)
            with col1:
                max_pages = st.number_input(
                    "Max Pages",
                    min_value=1,
                    max_value=50,
                    value=10,
                    help="Pages to extract from PDF"
                )
            with col2:
                summary_length = st.selectbox(
                    "Summary Type",
                    ["short", "medium", "long"],
                    help="Summary length preference"
                )
        
        st.divider()
        
        # Info section
        with st.container():
            st.markdown("### ℹ️ About")
            st.markdown("""
            **Features:**
            - 🔍 Advanced PDF extraction
            - 🤖 AI-powered analysis
            - 🎨 Professional presentations
            - 💾 Instant download
            
            **Tech Stack:**
            - Streamlit
            - Google Gemini
            - Python PPTX
            """)
        
        st.divider()
        st.caption("© 2024 Research Paper PPT Generator")
    
    # Main content area with progress indicator
    col1, col2, col3 = st.columns(3)
    with col1:
        step1_done = st.session_state.progress_stage >= 1
        st.metric("Step 1", "Upload", "✅" if step1_done else "⏳")
    with col2:
        step2_done = st.session_state.progress_stage >= 2
        st.metric("Step 2", "Analysis", "✅" if step2_done else "⏳")
    with col3:
        step3_done = st.session_state.progress_stage >= 3
        st.metric("Step 3", "Generate", "✅" if step3_done else "⏳")
    
    st.markdown("---")
    
    # Step 1: PDF Upload
    with st.container():
        st.markdown("## 📤 Step 1: Upload Research Paper")
        
        col1, col2 = st.columns([2, 1])
        with col1:
            uploaded_file = st.file_uploader(
                "Choose your research paper PDF",
                type="pdf",
                help="Select a PDF file containing your research paper"
            )
        with col2:
            if uploaded_file:
                file_size = uploaded_file.size / (1024 * 1024)  # Convert to MB
                st.success(f"✅ File uploaded\n{file_size:.2f} MB")
    
    if uploaded_file is not None:
        st.session_state.progress_stage = 1
        
        # Validate API key
        if not demo_mode and not gemini_api_key:
            st.error("❌ API Key Required or Enable Demo Mode")
            st.warning("Please enter your Gemini API Key in the sidebar or enable Demo Mode to continue.", icon="⚠️")
            st.markdown("[Get your free API key →](https://aistudio.google.com/app/apikey)")
            return
        
        try:
            # Step 1: Extract PDF
            with st.container():
                st.markdown("---")
                st.markdown("## 🔍 Step 1: Extracting PDF Content")
                
                progress_placeholder = st.empty()
                status_placeholder = st.empty()
                
                with progress_placeholder.container():
                    progress_bar = st.progress(0)
                
                with st.spinner("📖 Extracting text from PDF..."):
                    progress_bar.progress(25)
                    status_placeholder.info("Reading PDF file...", icon="📄")
                    
                    paper_text = extract_text_from_pdf_with_limit(
                        uploaded_file, 
                        max_pages=max_pages
                    )
                    
                    progress_bar.progress(100)
                    status_placeholder.empty()
                
                # Success message
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.success("✅ PDF Extracted", icon="✅")
                with col2:
                    word_count = len(paper_text.split())
                    st.metric("Words", f"{word_count:,}")
                with col3:
                    st.metric("Characters", f"{len(paper_text):,}")
                
                # Preview section
                with st.expander("📋 Preview Extracted Text"):
                    preview_text = paper_text[:1000] + "..." if len(paper_text) > 1000 else paper_text
                    st.code(preview_text, language="text")
            
            # Step 2: AI Analysis
            with st.container():
                st.markdown("---")
                st.markdown("## 🤖 Step 2: Analyzing with Gemini AI")
                
                progress_placeholder2 = st.empty()
                status_placeholder2 = st.empty()
                
                with progress_placeholder2.container():
                    progress_bar2 = st.progress(0)
                
                with st.spinner("🤖 Analyzing paper with AI..."):
                    progress_bar2.progress(25)
                    status_msg = "Loading demo data..." if demo_mode else "Initializing Gemini API..."
                    status_placeholder2.info(status_msg, icon="🔄")
                    
                    analyzer = PaperAnalyzer(api_key=gemini_api_key, demo_mode=demo_mode)
                    
                    progress_bar2.progress(50)
                    status_placeholder2.info("Processing paper content...", icon="⚙️")
                    
                    # Get comprehensive analysis with a single Gemini request
                    analysis_data = analyzer.analyze_paper(paper_text)
                    
                    progress_bar2.progress(100)
                    status_placeholder2.empty()
                
                st.session_state.progress_stage = 2
                st.success("✅ Analysis Complete", icon="🎉")
            
            # Step 3: Display Results
            with st.container():
                st.markdown("---")
                st.markdown("## 📊 Step 3: Analysis Results")
                
                # Display difficulty score and ELI5 explanation in cards
                col1, col2 = st.columns([1, 2])
                
                with col1:
                    difficulty = analysis_data.get("difficulty_score", {})
                    if isinstance(difficulty, dict):
                        score = difficulty.get("score", 0)
                        color = "🟢" if score <= 3 else "🟡" if score <= 6 else "🔴"
                        st.metric("Difficulty Level", f"{color} {score}/10")
                
                with col2:
                    st.markdown("""
                    <div class="card">
                        <h4>🎓 Beginner Explanation</h4>
                    </div>
                    """, unsafe_allow_html=True)
                    st.write(analysis_data.get("beginner_explanation", "N/A"))
                
                # Core analysis sections
                col1, col2 = st.columns(2)
                
                with col1:
                    with st.container():
                        st.markdown("""
                        <div class="card">
                            <h4>📌 Title</h4>
                        </div>
                        """, unsafe_allow_html=True)
                        st.write(analysis_data.get("title", "N/A"))
                
                with col2:
                    with st.container():
                        st.markdown("""
                        <div class="card">
                            <h4>❓ Problem Statement</h4>
                        </div>
                        """, unsafe_allow_html=True)
                        st.write(analysis_data.get("problem_statement", "N/A"))
                
                col3, col4 = st.columns(2)

                with col3:
                    with st.container():
                        st.markdown("""
                        <div class="card">
                            <h4>📝 Abstract Summary</h4>
                        </div>
                        """, unsafe_allow_html=True)
                        st.write(analysis_data.get("abstract_summary", "N/A"))

                with col4:
                    with st.container():
                        st.markdown("""
                        <div class="card">
                            <h4>🔑 Keywords</h4>
                        </div>
                        """, unsafe_allow_html=True)
                        keywords = analysis_data.get("keywords", [])
                        if isinstance(keywords, list):
                            keywords = ", ".join([str(k) for k in keywords if k])
                        st.write(keywords or "N/A")

                col5, col6 = st.columns(2)
                
                with col5:
                    with st.container():
                        st.markdown("""
                        <div class="card">
                            <h4>🎯 Objectives</h4>
                        </div>
                        """, unsafe_allow_html=True)
                        st.write(analysis_data.get("objectives", "N/A"))
                
                with col6:
                    with st.container():
                        st.markdown("""
                        <div class="card">
                            <h4>🔬 Methodology</h4>
                        </div>
                        """, unsafe_allow_html=True)
                        st.write(analysis_data.get("methodology", "N/A"))
                
                col7, col8 = st.columns(2)
                
                with col7:
                    with st.container():
                        st.markdown("""
                        <div class="card">
                            <h4>📈 Results</h4>
                        </div>
                        """, unsafe_allow_html=True)
                        st.write(analysis_data.get("results", "N/A"))
                
                with col8:
                    with st.container():
                        st.markdown("""
                        <div class="card">
                            <h4>✅ Conclusion</h4>
                        </div>
                        """, unsafe_allow_html=True)
                        st.write(analysis_data.get("conclusion", "N/A"))
                
                # Extended analysis sections
                col9, col10 = st.columns(2)
                
                with col9:
                    with st.container():
                        st.markdown("""
                        <div class="card">
                            <h4>⭐ Key Contributions</h4>
                        </div>
                        """, unsafe_allow_html=True)
                        st.write(analysis_data.get("key_contributions", "N/A"))
                
                with col10:
                    with st.container():
                        st.markdown("""
                        <div class="card">
                            <h4>🔍 Research Gaps</h4>
                        </div>
                        """, unsafe_allow_html=True)
                        st.write(analysis_data.get("research_gaps", "N/A"))
                
                with st.container():
                    st.markdown("""
                    <div class="card">
                        <h4>🚀 Future Scope</h4>
                    </div>
                    """, unsafe_allow_html=True)
                    st.write(analysis_data.get("future_scope", "N/A"))
                
                with st.container():
                    st.markdown("""
                    <div class="card">
                        <h4>💡 Future Opportunities</h4>
                    </div>
                    """, unsafe_allow_html=True)
                    st.write(analysis_data.get("future_opportunities", "N/A"))
            
            # Step 4: Generate Presentation
            with st.container():
                st.markdown("---")
                st.markdown("## 🎨 Step 4: Generate PowerPoint Presentation")
                
                col1, col2 = st.columns(2)
                with col1:
                    quick_gen = st.button("⚡ Quick Generate", key="quick_generate", use_container_width=True)
                
                with col2:
                    std_gen = st.button("🎨 Full Generate", key="standard_generate", use_container_width=True)
                
                if quick_gen or std_gen:
                    with st.spinner("Creating PowerPoint presentation..."):
                        progress_bar3 = st.progress(0)
                        status_placeholder3 = st.empty()
                        
                        progress_bar3.progress(25)
                        status_placeholder3.info("Preparing slides...", icon="📑")
                        
                        # Generate professional presentation from analysis
                        output_file = f"{uploaded_file.name.replace('.pdf', '')}_presentation.pptx"
                        
                        progress_bar3.progress(50)
                        status_placeholder3.info("Building presentation...", icon="🏗️")
                        
                        ppt_path = generate_presentation_from_analysis(analysis_data, output_file)
                        
                        progress_bar3.progress(75)
                        status_placeholder3.info("Finalizing...", icon="✨")
                        
                        # Read file for download
                        with open(ppt_path, "rb") as f:
                            ppt_bytes = f.read()
                        
                        progress_bar3.progress(100)
                        status_placeholder3.empty()
                        
                        st.session_state.progress_stage = 3
                    
                    # Success section
                    st.success("✅ PowerPoint Presentation Generated Successfully!", icon="🎉")
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.info(f"📁 Saved at: {ppt_path}")
                    with col2:
                        file_size = len(ppt_bytes) / 1024  # Convert to KB
                        st.metric("File Size", f"{file_size:.2f} KB")
                    
                    st.markdown("---")
                    
                    # Download button
                    col1, col2, col3 = st.columns([1, 2, 1])
                    with col2:
                        st.download_button(
                            label="📥 Download PowerPoint Presentation",
                            data=ppt_bytes,
                            file_name=output_file,
                            mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                            key="download_ppt",
                            use_container_width=True
                        )
                    
                    st.markdown("---")
                    
                    # Next steps
                    with st.container():
                        st.markdown("### 🎓 Next Steps")
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.markdown("✅ **Download**\nSave your presentation")
                        with col2:
                            st.markdown("✏️ **Customize**\nEdit in PowerPoint")
                        with col3:
                            st.markdown("🎤 **Present**\nShare with your audience")
        
        except ValueError as e:
            st.error(f"❌ Input Error: {str(e)}")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.markdown("Please try again with a different PDF or contact support.")
    
    else:
        # Welcome screen
        st.markdown("---")
        with st.container():
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.markdown("""
                ### 🎯 Getting Started
                
                1. **Prepare** your research paper (PDF format)
                2. **Upload** the file using the uploader
                3. **Configure** your API key and settings
                4. **Generate** your professional presentation
                5. **Download** and share your slides
                """)
            
            with col2:
                st.markdown("""
                ### ✨ Features
                
                ✅ Advanced PDF text extraction
                ✅ AI-powered content analysis
                ✅ Professional slide design
                ✅ Instant PowerPoint generation
                ✅ One-click download
                
                ### 🔧 Requirements
                
                - Valid research paper (PDF)
                - Gemini API key
                - 2-5 minutes processing time
                """)
        
        st.markdown("---")
        
        # Feature highlights
        st.markdown("### 💡 How It Works")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            #### 1️⃣ Extract
            Upload your PDF and we'll extract all text and content
            """)
        
        with col2:
            st.markdown("""
            #### 2️⃣ Analyze
            AI analyzes your paper to identify key sections
            """)
        
        with col3:
            st.markdown("""
            #### 3️⃣ Generate
            Create a polished presentation automatically
            """)


if __name__ == "__main__":
    main()
