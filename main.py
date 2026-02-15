#!/usr/bin/env python3
"""
AI-Powered Receipt Analyzer with LLM Insights
Main entry point for the application

Usage:
    python main.py --help
    python main.py --image path/to/receipt.jpg
    python main.py --web  # Launch web interface
"""

import argparse
import os
import sys
from datetime import datetime
import json

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from image_processor import ReceiptImageProcessor
from data_parser import ReceiptDataParser
from expense_categorizer import ExpenseCategorizer
from spending_analyzer import SpendingAnalyzer
from llm_advisor import LLMFinancialAdvisor

def process_receipt_image(image_path, ocr_method='easyocr', api_key=None):
    """
    Process a single receipt image and return comprehensive analysis
    """
    print(f"🚀 Processing receipt: {image_path}")
    
    try:
        # Initialize processors
        image_processor = ReceiptImageProcessor()
        data_parser = ReceiptDataParser()
        categorizer = ExpenseCategorizer()
        analyzer = SpendingAnalyzer()
        
        # Step 1: Extract text
        print("🔍 Extracting text from receipt...")
        extracted_text = image_processor.extract_text(image_path, method=ocr_method)
        
        if not extracted_text:
            print("❌ Failed to extract text from the receipt.")
            return None
        
        print(f"✅ Text extracted successfully ({len(extracted_text)} characters)")
        
        # Step 2: Parse receipt data
        print("📋 Parsing receipt data...")
        parsed_data = data_parser.parse_receipt(extracted_text)
        
        if parsed_data['error']:
            print(f"❌ Error parsing receipt: {parsed_data['error']}")
            return None
        
        print(f"✅ Parsed {parsed_data['item_count']} items")
        
        # Step 3: Categorize expenses
        print("🏷️ Categorizing expenses...")
        categorized_items = categorizer.categorize_expenses(parsed_data['items'])
        category_summary = categorizer.get_category_summary(categorized_items)
        
        print(f"✅ Categorized into {len(category_summary)} categories")
        
        # Step 4: Analyze spending
        print("📊 Analyzing spending patterns...")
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
                print("🤖 Generating AI financial advice...")
                llm_advisor = LLMFinancialAdvisor(api_key)
                llm_advice = llm_advisor.generate_financial_advice(spending_metrics, category_summary, anomalies)
                savings_tips = llm_advisor.generate_savings_tips(category_summary)
                print("✅ AI advice generated successfully")
            except Exception as e:
                print(f"⚠️ Could not generate AI advice: {str(e)}")
        
        # Compile results
        results = {
            'timestamp': datetime.now().isoformat(),
            'image_path': image_path,
            'ocr_method': ocr_method,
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
            'extracted_text': extracted_text
        }
        
        return results
        
    except Exception as e:
        print(f"❌ Error processing receipt: {str(e)}")
        return None

def print_analysis_results(results):
    """
    Print analysis results in a formatted way
    """
    if not results:
        return
    
    print("\n" + "="*60)
    print("🧾 RECEIPT ANALYSIS RESULTS")
    print("="*60)
    
    # Basic metrics
    metrics = results['spending_metrics']
    print(f"\n📊 SPENDING OVERVIEW:")
    print(f"   Total Spending: ${metrics.get('total_spending', 0):.2f}")
    print(f"   Total Items: {metrics.get('total_items', 0)}")
    print(f"   Average Item Price: ${metrics.get('average_item_price', 0):.2f}")
    print(f"   Categories: {metrics.get('category_diversity', 0)}")
    
    # Category breakdown
    print(f"\n🏷️ CATEGORY BREAKDOWN:")
    for category, data in results['category_summary'].items():
        print(f"   {category}: ${data['total_amount']:.2f} ({data['percentage']:.1f}%) - {data['item_count']} items")
    
    # Insights
    if results['insights']:
        print(f"\n🔍 SPENDING INSIGHTS:")
        for insight in results['insights']:
            print(f"   • {insight}")
    
    # Anomalies
    if results['anomalies']:
        print(f"\n⚠️ SPENDING ANOMALIES:")
        for anomaly in results['anomalies']:
            print(f"   • {anomaly['message']}")
    
    # AI Advice
    if results['llm_advice']:
        print(f"\n🤖 AI FINANCIAL ADVICE:")
        print(f"   {results['llm_advice']}")
    
    # Savings Tips
    if results['savings_tips']:
        print(f"\n💡 MONEY-SAVING TIPS:")
        for i, tip in enumerate(results['savings_tips'], 1):
            print(f"   {i}. {tip}")
    
    print("\n" + "="*60)

def save_results(results, output_file=None):
    """
    Save analysis results to a JSON file
    """
    if not results:
        return
    
    if not output_file:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"receipt_analysis_{timestamp}.json"
    
    try:
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2, default=str)
        print(f"\n💾 Results saved to: {output_file}")
    except Exception as e:
        print(f"❌ Error saving results: {str(e)}")

def launch_web_interface():
    """
    Launch the Streamlit web interface
    """
    print("🌐 Launching web interface...")
    print("📝 Open your browser and go to: http://localhost:8501")
    print("⚠️ Make sure you have Streamlit installed: pip install streamlit")
    
    try:
        import subprocess
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error launching web interface: {str(e)}")
        print("💡 Make sure Streamlit is installed: pip install streamlit")
    except ImportError:
        print("❌ Streamlit not found. Install it with: pip install streamlit")

def main():
    parser = argparse.ArgumentParser(
        description="AI-Powered Receipt Analyzer with LLM Insights",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --image receipt.jpg                    # Process single image
  python main.py --image receipt.jpg --ocr tesseract   # Use Tesseract OCR
  python main.py --image receipt.jpg --save results.json  # Save results
  python main.py --web                                 # Launch web interface
        """
    )
    
    parser.add_argument('--image', '-i', type=str, help='Path to receipt image')
    parser.add_argument('--ocr', type=str, choices=['easyocr', 'tesseract'], 
                       default='easyocr', help='OCR method to use (default: easyocr)')
    parser.add_argument('--api-key', type=str, help='Google API key for LLM advice')
    parser.add_argument('--save', '-s', type=str, help='Save results to JSON file')
    parser.add_argument('--web', action='store_true', help='Launch web interface')
    parser.add_argument('--quiet', '-q', action='store_true', help='Minimal output')
    
    args = parser.parse_args()
    
    if args.web:
        launch_web_interface()
        return
    
    if not args.image:
        parser.print_help()
        print("\n❌ Please provide an image path or use --web for the interface")
        return
    
    if not os.path.exists(args.image):
        print(f"❌ Image file not found: {args.image}")
        return
    
    # Get API key from argument or environment
    api_key = args.api_key or os.getenv('GOOGLE_API_KEY')
    
    # Process the receipt
    results = process_receipt_image(args.image, args.ocr, api_key)
    
    if results:
        if not args.quiet:
            print_analysis_results(results)
        
        if args.save:
            save_results(results, args.save)
        
        print("✅ Receipt analysis completed successfully!")
    else:
        print("❌ Failed to analyze receipt")
        sys.exit(1)

if __name__ == "__main__":
    main()
