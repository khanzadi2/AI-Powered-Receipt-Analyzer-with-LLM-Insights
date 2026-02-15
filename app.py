import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
import sys
from datetime import datetime
import json
import time
import random

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from image_processor import ReceiptImageProcessor
from data_parser import ReceiptDataParser
from expense_categorizer import ExpenseCategorizer
from spending_analyzer import SpendingAnalyzer
from llm_advisor import LLMFinancialAdvisor
from utils import HumanizedMessages, ProgressIndicator, HumanizedFormatter, HumanizedInteractions

# Page configuration
st.set_page_config(
    page_title="AI-Powered Receipt Analyzer",
    page_icon="🧾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .insight-box {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
        margin: 1rem 0;
    }
    .category-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        border: 1px solid #dee2e6;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'processed_receipts' not in st.session_state:
    st.session_state.processed_receipts = []
if 'current_analysis' not in st.session_state:
    st.session_state.current_analysis = None

def main():
    # Header with random welcome message
    welcome_msg = HumanizedMessages.get_random_message(HumanizedMessages.WELCOME_MESSAGES)
    st.markdown(f'<h1 class="main-header">{welcome_msg}</h1>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("🔧 Let's Get Started")
        
        # OCR Method Selection with friendly labels
        ocr_method = st.selectbox(
            "Choose Your Text Reader",
            ["easyocr", "tesseract"],
            format_func=lambda x: "EasyOCR (Recommended)" if x == "easyocr" else "Tesseract (Advanced)",
            help="Pick the method that works best for your receipts"
        )
        
        # API Key for LLM with encouraging message
        api_key = st.text_input(
            "✨ Your AI Assistant Key",
            type="password",
            help="Add your Google Gemini key for personalized financial advice"
        )
        
        if api_key:
            st.success("🎉 AI features ready to go!")
        else:
            st.info("💡 Add an API key to unlock AI-powered insights")
        
        st.markdown("---")
        
        # Upload Section with friendly messaging
        st.header("📤 Upload Your Receipt")
        uploaded_file = st.file_uploader(
            "Choose a receipt image",
            type=['png', 'jpg', 'jpeg'],
            help="Upload a clear photo of your receipt - the clearer, the better!"
        )
        
        if uploaded_file is not None:
            # Save uploaded file temporarily
            temp_path = f"temp_receipt_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            st.success(f"📸 Great! Receipt uploaded: {uploaded_file.name}")
            st.info("💡 Tip: Make sure the text is clear and well-lit for best results")
            
            # Process button with encouraging text
            if st.button("🚀 Analyze My Receipt", type="primary"):
                with st.spinner("🔍 Working magic on your receipt..."):
                    process_receipt(temp_path, ocr_method, api_key)
    
    # Main content area
    if st.session_state.current_analysis:
        display_analysis_results()
    else:
        # Enhanced welcome message
        st.markdown(f"""
        <div style="text-align: center; padding: 2rem;">
            <h2>{HumanizedMessages.get_random_message(HumanizedMessages.WELCOME_MESSAGES)}</h2>
            <p>Transform your receipts into actionable financial insights with AI-powered analysis! 🤖✨</p>
            <br>
            <h3>🚀 What Makes This Special:</h3>
            <ul style="text-align: left; max-width: 600px; margin: 0 auto;">
                <li><strong>📸 Smart Text Reading:</strong> Our AI reads your receipts like a pro</li>
                <li><strong>🏷️ Auto-Categorization:</strong> Automatically sorts expenses into smart categories</li>
                <li><strong>📊 Visual Insights:</strong> Beautiful charts that make sense of your spending</li>
                <li><strong>🤖 Personalized Advice:</strong> AI-powered tips tailored to your habits</li>
                <li><strong>� Actionable Tips:</strong> Real suggestions to save money and budget better</li>
            </ul>
            <br>
            <p><strong>Ready to start? Upload a receipt above and let's begin! 🎯</strong></p>
        </div>
        """, unsafe_allow_html=True)

def process_receipt(image_path, ocr_method, api_key):
    """Process the receipt image and generate analysis with humanized experience"""
    try:
        # Initialize processors
        image_processor = ReceiptImageProcessor()
        data_parser = ReceiptDataParser()
        categorizer = ExpenseCategorizer()
        analyzer = SpendingAnalyzer()
        
        # Step 1: Extract text with humanized messaging
        processing_msg = HumanizedMessages.get_random_message(HumanizedMessages.PROCESSING_MESSAGES)
        st.info(f"📸 {processing_msg}")
        
        extracted_text = image_processor.extract_text(image_path, method=ocr_method)
        
        if not extracted_text:
            st.error("😅 Oops! I couldn't read the text from your receipt. Try uploading a clearer photo with better lighting!")
            return
        
        st.success("✨ Great! Text extracted successfully!")
        
        # Step 2: Parse receipt data
        processing_msg = HumanizedMessages.get_random_message(HumanizedMessages.PROCESSING_MESSAGES)
        st.info(f"📋 {processing_msg}")
        
        parsed_data = data_parser.parse_receipt(extracted_text)
        
        if parsed_data['error']:
            st.error(f"❌ Hmm, I had trouble understanding the receipt format: {parsed_data['error']}")
            return
        
        item_count = parsed_data['item_count']
        st.success(f"🎉 Found {HumanizedFormatter.pluralize(item_count, 'item')} in your receipt!")
        
        # Step 3: Categorize expenses
        processing_msg = HumanizedMessages.get_random_message(HumanizedMessages.PROCESSING_MESSAGES)
        st.info(f"🏷️ {processing_msg}")
        
        categorized_items = categorizer.categorize_expenses(parsed_data['items'])
        category_summary = categorizer.get_category_summary(categorized_items)
        
        category_count = len(category_summary)
        st.success(f"📊 Organized into {HumanizedFormatter.pluralize(category_count, 'category')}!")
        
        # Step 4: Analyze spending
        processing_msg = HumanizedMessages.get_random_message(HumanizedMessages.PROCESSING_MESSAGES)
        st.info(f"🔍 {processing_msg}")
        
        spending_metrics = analyzer.calculate_spending_metrics(category_summary)
        anomalies = analyzer.identify_spending_anomalies(category_summary)
        insights = analyzer.generate_spending_insights(category_summary, anomalies)
        chart_data = analyzer.create_spending_chart_data(category_summary)
        comparison = analyzer.compare_with_benchmarks(category_summary)
        
        # Step 5: Generate LLM advice (if API key provided)
        llm_advice = ""
        savings_tips = []
        if api_key:
            try:
                st.info("🤖 Consulting your AI financial advisor...")
                llm_advisor = LLMFinancialAdvisor(api_key)
                llm_advice = llm_advisor.generate_financial_advice(spending_metrics, category_summary, anomalies)
                savings_tips = llm_advisor.generate_savings_tips(category_summary)
                st.success("💡 AI advice generated successfully!")
            except Exception as e:
                st.warning(f"⚠️ Couldn't connect to AI advisor: {str(e)}")
        
        # Store results in session state
        st.session_state.current_analysis = {
            'parsed_data': parsed_data,
            'categorized_items': categorized_items,
            'category_summary': category_summary,
            'spending_metrics': spending_metrics,
            'anomalies': anomalies,
            'insights': insights,
            'chart_data': chart_data,
            'comparison': comparison,
            'llm_advice': llm_advice,
            'savings_tips': savings_tips,
            'extracted_text': extracted_text,
            'processed_at': datetime.now()
        }
        
        # Add to history
        st.session_state.processed_receipts.append({
            'timestamp': datetime.now(),
            'total': spending_metrics.get('total_spending', 0),
            'category_summary': category_summary
        })
        
        # Clean up temp file
        if os.path.exists(image_path):
            os.remove(image_path)
        
        # Success message with encouragement
        success_msg = HumanizedMessages.get_random_message(HumanizedMessages.SUCCESS_MESSAGES)
        st.success(f"{success_msg}")
        st.balloons()  # Add celebration effect
        
        time.sleep(1)  # Brief pause for effect
        st.rerun()
        
    except Exception as e:
        st.error(f"😅 Something went wrong while analyzing your receipt: {str(e)}")
        st.info("💡 Try uploading a clearer photo or using a different OCR method")
        # Clean up temp file on error
        if os.path.exists(image_path):
            os.remove(image_path)

def display_analysis_results():
    """Display the comprehensive analysis results with humanized experience"""
    analysis = st.session_state.current_analysis
    
    # Success message with random encouragement
    encouragement = HumanizedMessages.get_random_message(HumanizedMessages.ENCOURAGEMENT_MESSAGES)
    st.success(f"🎉 {encouragement}")
    
    # Metrics Overview with human-friendly formatting
    st.header("📊 Your Spending Overview")
    
    metrics = analysis['spending_metrics']
    total_spending = metrics.get('total_spending', 0)
    spending_level = HumanizedFormatter.get_spending_level(total_spending)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <h4>Total Spending</h4>
            <h2 style="color: #e74c3c;">{HumanizedMessages.format_currency(total_spending)}</h2>
            <p style="font-size: 0.9em; color: #666;">{spending_level}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        item_count = metrics.get('total_items', 0)
        st.markdown(f"""
        <div class="metric-card">
            <h4>Items Purchased</h4>
            <h2 style="color: #3498db;">{item_count}</h2>
            <p style="font-size: 0.9em; color: #666;">{HumanizedFormatter.pluralize(item_count, 'item')}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        avg_price = metrics.get('average_item_price', 0)
        st.markdown(f"""
        <div class="metric-card">
            <h4>Average Cost</h4>
            <h2 style="color: #2ecc71;">{HumanizedMessages.format_currency(avg_price)}</h2>
            <p style="font-size: 0.9em; color: #666;">per item</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        category_count = metrics.get('category_diversity', 0)
        st.markdown(f"""
        <div class="metric-card">
            <h4>Categories</h4>
            <h2 style="color: #f39c12;">{category_count}</h2>
            <p style="font-size: 0.9em; color: #666;">{HumanizedFormatter.pluralize(category_count, 'category')}</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Financial Health Score
    health_score = HumanizedFormatter.get_financial_health_score(analysis)
    st.markdown(f"""
    <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                border-radius: 10px; color: white; margin: 1rem 0;">
        <h3>💯 Your Financial Health Score</h3>
        <h1>{health_score['score']}/100 {health_score['emoji']}</h1>
        <h4>Grade: {health_score['grade']}</h4>
    </div>
    """, unsafe_allow_html=True)
    
    if health_score['feedback']:
        for feedback in health_score['feedback']:
            st.info(f"💡 {feedback}")
    
    # Charts Section
    st.header("📈 Visual Insights")
    
    if analysis['chart_data']:
        col1, col2 = st.columns(2)
        
        with col1:
            # Pie Chart with friendly title
            fig_pie = go.Figure(data=[go.Pie(
                labels=analysis['chart_data']['pie_chart']['labels'],
                values=analysis['chart_data']['pie_chart']['values'],
                hole=0.3,
                marker_colors=analysis['chart_data']['colors'],
                hovertemplate='<b>%{label}</b><br>Amount: $%{value:,.2f}<br>Percentage: %{percent}<extra></extra>'
            )])
            fig_pie.update_layout(
                title="Where Your Money Went 🎯",
                font=dict(size=12),
                showlegend=True,
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
            )
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with col2:
            # Bar Chart with friendly title
            fig_bar = go.Figure(data=[go.Bar(
                x=analysis['chart_data']['bar_chart']['categories'],
                y=analysis['chart_data']['bar_chart']['amounts'],
                marker_color=analysis['chart_data']['colors'],
                hovertemplate='<b>%{x}</b><br>Amount: $%{y:,.2f}<extra></extra>'
            )])
            fig_bar.update_layout(
                title="Spending by Category 📊",
                xaxis_title="Category",
                yaxis_title="Amount ($)",
                font=dict(size=12)
            )
            st.plotly_chart(fig_bar, use_container_width=True)
    
    # Category Breakdown with enhanced details
    st.header("🏷️ Category Details")
    
    for category, data in analysis['category_summary'].items():
        friendly_category = HumanizedInteractions.friendly_category_name(category)
        emoji = HumanizedMessages.get_spending_emoji(category, data['total_amount'])
        
        with st.expander(f"{emoji} {friendly_category} - {HumanizedMessages.format_currency(data['total_amount'])} ({HumanizedMessages.format_percentage(data['percentage'])})"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.write(f"**Total Amount:** {HumanizedMessages.format_currency(data['total_amount'])}")
                st.write(f"**Item Count:** {HumanizedFormatter.pluralize(data['item_count'], 'item')}")
                st.write(f"**Average per Item:** {HumanizedMessages.format_currency(data['total_amount']/data['item_count'])}")
                
                # Add motivational insight
                insight = HumanizedInteractions.motivational_insight(category, data['percentage'])
                st.info(f"💭 {insight}")
            
            with col2:
                if data['items']:
                    items_df = pd.DataFrame(data['items'])
                    st.write("**Items:**")
                    st.dataframe(
                        items_df[['name', 'quantity', 'unit_price', 'total_price']].rename(columns={
                            'name': 'Item', 'quantity': 'Qty', 'unit_price': 'Unit Price', 'total_price': 'Total'
                        }), 
                        use_container_width=True
                    )
    
    # AI Insights with humanized presentation
    if analysis['llm_advice']:
        insight_msg = HumanizedMessages.get_random_message(HumanizedMessages.INSIGHT_MESSAGES)
        st.header(f"🤖 {insight_msg}")
        st.markdown(f'<div class="insight-box">{analysis["llm_advice"]}</div>', unsafe_allow_html=True)
    
    # Savings Tips with friendly presentation
    if analysis['savings_tips']:
        st.header("💡 Money-Saving Tips Just For You")
        for i, tip in enumerate(analysis['savings_tips'], 1):
            st.markdown(f"""
            <div style="padding: 0.8rem; margin: 0.5rem 0; background: #f0f8ff; border-radius: 8px; border-left: 4px solid #4CAF50;">
                <strong>Tip {i}:</strong> {tip}
            </div>
            """, unsafe_allow_html=True)
    
    # Spending Insights with encouraging tone
    if analysis['insights']:
        st.header("🔍 What Your Spending Tells Us")
        for insight in analysis['insights']:
            st.markdown(f"• {insight}")
    
    # Anomalies with helpful suggestions
    if analysis['anomalies']:
        st.header("⚠️ Spending Patterns to Watch")
        for anomaly in analysis['anomalies']:
            st.warning(anomaly['message'])
    
    # Raw Data (for debugging) - collapsed by default
    with st.expander("🔧 Technical Details (for curious minds)"):
        st.text_area("OCR Extracted Text", analysis['extracted_text'], height=200)
    
    # Action buttons with friendly labels
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📤 Analyze Another Receipt", type="primary"):
            st.session_state.current_analysis = None
            st.rerun()
    
    with col2:
        if st.button("💾 Save Analysis"):
            # Simple save functionality
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"receipt_analysis_{timestamp}.txt"
            
            # Create a simple text report
            report = f"""
Receipt Analysis Report - {datetime.now().strftime("%B %d, %Y at %I:%M %p")}
{'='*50}

SPENDING SUMMARY:
Total: {HumanizedMessages.format_currency(total_spending)}
Items: {item_count}
Categories: {category_count}
Financial Health Score: {health_score['score']}/100 ({health_score['grade']})

CATEGORY BREAKDOWN:
"""
            for category, data in analysis['category_summary'].items():
                report += f"- {category}: {HumanizedMessages.format_currency(data['total_amount'])} ({HumanizedMessages.format_percentage(data['percentage'])})\n"
            
            if analysis['llm_advice']:
                report += f"\nAI ADVICE:\n{analysis['llm_advice']}\n"
            
            st.download_button(
                label="📄 Download Report",
                data=report,
                file_name=filename,
                mime="text/plain"
            )

if __name__ == "__main__":
    main()
