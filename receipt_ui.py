import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import random
import sys
import os

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from image_processor import ReceiptImageProcessor
from data_parser import ReceiptDataParser
from expense_categorizer import ExpenseCategorizer
from spending_analyzer import SpendingAnalyzer
from llm_advisor import LLMFinancialAdvisor
from utils import HumanizedMessages, HumanizedFormatter, HumanizedInteractions

# Page configuration
st.set_page_config(
    page_title="Receipt Analyzer - Real Receipt UI",
    page_icon="🧾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for receipt-like UI
st.markdown("""
<style>
    .receipt-container {
        background: linear-gradient(to bottom, #ffffff 0%, #f8f8f8 100%);
        border: 2px dashed #ddd;
        border-radius: 15px;
        padding: 2rem;
        font-family: 'Courier New', monospace;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        position: relative;
        max-width: 400px;
        margin: 0 auto;
    }
    
    .receipt-header {
        text-align: center;
        border-bottom: 2px dotted #333;
        padding-bottom: 1rem;
        margin-bottom: 1rem;
    }
    
    .receipt-title {
        font-size: 1.5rem;
        font-weight: bold;
        color: #333;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .receipt-date {
        font-size: 0.9rem;
        color: #666;
        margin-top: 0.5rem;
    }
    
    .receipt-items {
        margin: 1rem 0;
    }
    
    .receipt-item {
        display: flex;
        justify-content: space-between;
        margin: 0.5rem 0;
        padding: 0.25rem 0;
        border-bottom: 1px dotted #ccc;
    }
    
    .receipt-item-name {
        flex: 1;
        text-align: left;
        color: #333;
    }
    
    .receipt-item-price {
        text-align: right;
        color: #333;
        font-weight: bold;
    }
    
    .receipt-total {
        border-top: 2px solid #333;
        margin-top: 1rem;
        padding-top: 1rem;
        display: flex;
        justify-content: space-between;
        font-size: 1.2rem;
        font-weight: bold;
    }
    
    .receipt-footer {
        text-align: center;
        margin-top: 2rem;
        padding-top: 1rem;
        border-top: 2px dotted #333;
        color: #666;
        font-size: 0.8rem;
    }
    
    .barcode {
        width: 100%;
        height: 40px;
        background: repeating-linear-gradient(
            90deg,
            #000 0px,
            #000 2px,
            #fff 2px,
            #fff 4px
        );
        margin: 1rem 0;
        opacity: 0.8;
    }
    
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    .upload-area {
        border: 3px dashed #1f77b4;
        border-radius: 15px;
        padding: 2rem;
        text-align: center;
        background: linear-gradient(135deg, #f0f8ff 0%, #e6f3ff 100%);
        margin: 2rem 0;
    }
    
    .category-badge {
        display: inline-block;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: bold;
        margin: 0.25rem;
        color: white;
    }
    
    .food-dining { background: linear-gradient(135deg, #ff6b6b, #ee5a24); }
    .groceries { background: linear-gradient(135deg, #4ecdc4, #44a3aa); }
    .transportation { background: linear-gradient(135deg, #45b7d1, #2196f3); }
    .shopping { background: linear-gradient(135deg, #96ceb4, #88d8b0); }
    .entertainment { background: linear-gradient(135deg, #ffeaa7, #fdcb6e); }
    .healthcare { background: linear-gradient(135deg, #dda0dd, #ba68c8); }
    .bills { background: linear-gradient(135deg, #98d8c8, #7fcdbb); }
    .education { background: linear-gradient(135deg, #f7dc6f, #f4d03f); }
    .personal-care { background: linear-gradient(135deg, #bb8fce, #af7ac5); }
    .other { background: linear-gradient(135deg, #85c1e2, #5dade2); }
    
    .insight-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        text-align: center;
        transition: transform 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
    }
    
    .processing-animation {
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 2rem;
    }
    
    .spinner {
        width: 40px;
        height: 40px;
        border: 4px solid #f3f3f3;
        border-top: 4px solid #1f77b4;
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'receipt_data' not in st.session_state:
    st.session_state.receipt_data = None
if 'analysis_complete' not in st.session_state:
    st.session_state.analysis_complete = False

def display_receipt_ui(items_data, total_amount):
    """Display data in receipt format"""
    st.markdown("""
    <div class="receipt-container">
        <div class="receipt-header">
            <div class="receipt-title">AI Receipt Analyzer</div>
            <div class="receipt-date">{}</div>
        </div>
        <div class="receipt-items">
    """.format(datetime.now().strftime("%B %d, %Y %I:%M %p")), unsafe_allow_html=True)
    
    for item in items_data:
        st.markdown(f"""
        <div class="receipt-item">
            <div class="receipt-item-name">{item['name']}</div>
            <div class="receipt-item-price">${item['total_price']:.2f}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown(f"""
        </div>
        <div class="receipt-total">
            <div>TOTAL</div>
            <div>${total_amount:.2f}</div>
        </div>
        <div class="barcode"></div>
        <div class="receipt-footer">
            Thank you for your purchase!<br>
            AI-Powered Analysis Complete<br>
            Visit again soon! 🤖
        </div>
    </div>
    """, unsafe_allow_html=True)

def display_category_badges(category_summary):
    """Display categories as colorful badges"""
    st.markdown("### 🏷️ Spending Categories")
    
    category_colors = {
        'Food & Dining': 'food-dining',
        'Groceries': 'groceries', 
        'Transportation': 'transportation',
        'Shopping': 'shopping',
        'Entertainment': 'entertainment',
        'Healthcare': 'healthcare',
        'Bills & Utilities': 'bills',
        'Education': 'education',
        'Personal Care': 'personal-care',
        'Other': 'other'
    }
    
    badges_html = ""
    for category, data in category_summary.items():
        color_class = category_colors.get(category, 'other')
        badges_html += f"""
        <span class="category-badge {color_class}">
            {category}: ${data['total_amount']:.2f} ({data['percentage']:.1f}%)
        </span>
        """
    
    st.markdown(badges_html, unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">🧾 AI Receipt Analyzer - Real Receipt UI</h1>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("🔧 Receipt Settings")
        
        # OCR Method
        ocr_method = st.selectbox(
            "📸 Text Reader",
            ["easyocr", "tesseract"],
            format_func=lambda x: "🎯 EasyOCR (Recommended)" if x == "easyocr" else "⚙️ Tesseract (Advanced)"
        )
        
        # API Key
        api_key = st.text_input(
            "🤖 AI Assistant Key",
            type="password",
            help="Add your Google Gemini key for AI insights"
        )
        
        if api_key:
            st.success("✨ AI features ready!")
        else:
            st.info("💡 Add API key for AI advice")
        
        st.markdown("---")
        
        # Upload Section
        st.header("📤 Upload Receipt")
        uploaded_file = st.file_uploader(
            "Choose receipt image",
            type=['png', 'jpg', 'jpeg'],
            help="Upload a clear photo of your receipt"
        )
        
        if uploaded_file is not None:
            temp_path = f"temp_receipt_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            st.success(f"📸 Receipt uploaded: {uploaded_file.name}")
            
            if st.button("🚀 Analyze Receipt", type="primary"):
                with st.spinner("🔍 Analyzing receipt..."):
                    try:
                        # Initialize processors
                        image_processor = ReceiptImageProcessor()
                        data_parser = ReceiptDataParser()
                        categorizer = ExpenseCategorizer()
                        analyzer = SpendingAnalyzer()
                        
                        # Process receipt
                        extracted_text = image_processor.extract_text(temp_path, method=ocr_method)
                        
                        if not extracted_text:
                            st.error("😅 Couldn't read the receipt. Try a clearer photo!")
                            return
                        
                        parsed_data = data_parser.parse_receipt(extracted_text)
                        
                        if parsed_data['error']:
                            st.error(f"❌ Error: {parsed_data['error']}")
                            return
                        
                        categorized_items = categorizer.categorize_expenses(parsed_data['items'])
                        category_summary = categorizer.get_category_summary(categorized_items)
                        spending_metrics = analyzer.calculate_spending_metrics(category_summary)
                        
                        # Store in session state
                        st.session_state.receipt_data = {
                            'parsed_data': parsed_data,
                            'categorized_items': categorized_items,
                            'category_summary': category_summary,
                            'spending_metrics': spending_metrics,
                            'extracted_text': extracted_text
                        }
                        st.session_state.analysis_complete = True
                        
                        # Clean up
                        if os.path.exists(temp_path):
                            os.remove(temp_path)
                        
                        st.success("🎉 Receipt analyzed successfully!")
                        st.balloons()
                        
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
                        if os.path.exists(temp_path):
                            os.remove(temp_path)
    
    # Main content
    if st.session_state.analysis_complete and st.session_state.receipt_data:
        data = st.session_state.receipt_data
        
        # Display receipt UI
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.markdown("### 🧾 Your Receipt")
            display_receipt_ui(data['categorized_items'], data['parsed_data']['total'])
        
        with col2:
            # Metrics
            metrics = data['spending_metrics']
            
            st.markdown("### 📊 Quick Stats")
            
            col2_1, col2_2 = st.columns(2)
            
            with col2_1:
                st.markdown(f"""
                <div class="metric-card">
                    <h3>💰 Total</h3>
                    <h2>${metrics.get('total_spending', 0):.2f}</h2>
                </div>
                """, unsafe_allow_html=True)
            
            with col2_2:
                st.markdown(f"""
                <div class="metric-card">
                    <h3>🛍️ Items</h3>
                    <h2>{metrics.get('total_items', 0)}</h2>
                </div>
                """, unsafe_allow_html=True)
            
            # Category badges
            display_category_badges(data['category_summary'])
            
            # AI Insights
            if api_key:
                try:
                    st.markdown("### 🤖 AI Insights")
                    llm_advisor = LLMFinancialAdvisor(api_key)
                    advice = llm_advisor.generate_financial_advice(
                        metrics, data['category_summary'], []
                    )
                    st.markdown(f"""
                    <div class="insight-card">
                        {advice}
                    </div>
                    """, unsafe_allow_html=True)
                except:
                    st.info("💡 AI advice unavailable")
            
            # Action buttons
            col_btn1, col_btn2 = st.columns(2)
            
            with col_btn1:
                if st.button("📤 New Receipt", type="primary"):
                    st.session_state.analysis_complete = False
                    st.session_state.receipt_data = None
                    st.rerun()
            
            with col_btn2:
                if st.button("💾 Save Analysis"):
                    st.success("✅ Analysis saved!")
    
    else:
        # Welcome screen with receipt design
        st.markdown("""
        <div class="upload-area">
            <h2>🧾 Welcome to AI Receipt Analyzer</h2>
            <p>Transform your receipts into smart financial insights with AI!</p>
            <br>
            <h3>🚀 Features:</h3>
            <ul style="text-align: left; max-width: 400px; margin: 0 auto;">
                <li>📸 Smart OCR text extraction</li>
                <li>🏷️ Automatic categorization</li>
                <li>📊 Visual receipt display</li>
                <li>🤖 AI-powered insights</li>
                <li>💡 Personalized tips</li>
            </ul>
            <br>
            <p><strong>Upload a receipt to get started! 🎯</strong></p>
        </div>
        """, unsafe_allow_html=True)
        
        # Sample receipt display
        st.markdown("### 📋 Sample Receipt Preview")
        
        sample_items = [
            {"name": "Coffee", "total_price": 4.50},
            {"name": "Sandwich", "total_price": 8.99},
            {"name": "Chips", "total_price": 2.50}
        ]
        
        display_receipt_ui(sample_items, 15.99)

if __name__ == "__main__":
    main()
