#!/usr/bin/env python3
"""
Demo script for AI-Powered Receipt Analyzer
Demonstrates the full workflow with sample data
"""

import os
import sys
from datetime import datetime

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from image_processor import ReceiptImageProcessor
from data_parser import ReceiptDataParser
from expense_categorizer import ExpenseCategorizer
from spending_analyzer import SpendingAnalyzer
from llm_advisor import LLMFinancialAdvisor

def demo_with_sample_text():
    """
    Demo the system with sample receipt text (no image required)
    """
    print("🚀 AI-Powered Receipt Analyzer Demo")
    print("=" * 50)
    
    # Sample receipt text (simulating OCR output)
    sample_receipt_text = """
    GROCERY STORE
    123 Main Street
    Tel: (555) 123-4567
    
    Date: 02/14/2026
    Time: 3:45 PM
    
    Milk 1 gallon @ 3.99
    Bread 2 @ 2.50
    Eggs 1 dozen @ 4.99
    Chicken Breast 2 lbs @ 8.99
    Rice 1 bag @ 5.99
    Tomatoes 2 lbs @ 3.49
    Cheese 1 pack @ 6.99
    Coffee 1 can @ 8.99
    
    SUBTOTAL 45.93
    TAX 3.67
    TOTAL 49.60
    
    CASH
    CHANGE 0.40
    Thank you for shopping!
    """
    
    print("📋 Sample Receipt Text:")
    print("-" * 30)
    print(sample_receipt_text)
    print("-" * 30)
    
    try:
        # Initialize processors
        print("\n🔧 Initializing components...")
        data_parser = ReceiptDataParser()
        categorizer = ExpenseCategorizer()
        analyzer = SpendingAnalyzer()
        
        # Step 1: Parse receipt data
        print("\n📊 Parsing receipt data...")
        parsed_data = data_parser.parse_receipt(sample_receipt_text)
        
        if parsed_data['error']:
            print(f"❌ Error: {parsed_data['error']}")
            return
        
        print(f"✅ Parsed {parsed_data['item_count']} items")
        print(f"   Total: ${parsed_data['total']:.2f}")
        
        # Step 2: Categorize expenses
        print("\n🏷️ Categorizing expenses...")
        categorized_items = categorizer.categorize_expenses(parsed_data['items'])
        category_summary = categorizer.get_category_summary(categorized_items)
        
        print(f"✅ Categorized into {len(category_summary)} categories:")
        for category, data in category_summary.items():
            print(f"   {category}: ${data['total_amount']:.2f} ({data['percentage']:.1f}%)")
        
        # Step 3: Analyze spending
        print("\n📈 Analyzing spending patterns...")
        spending_metrics = analyzer.calculate_spending_metrics(category_summary)
        anomalies = analyzer.identify_spending_anomalies(category_summary)
        insights = analyzer.generate_spending_insights(category_summary, anomalies)
        
        print(f"✅ Analysis complete:")
        print(f"   Total Spending: ${spending_metrics.get('total_spending', 0):.2f}")
        print(f"   Average Item Price: ${spending_metrics.get('average_item_price', 0):.2f}")
        print(f"   Categories: {spending_metrics.get('category_diversity', 0)}")
        
        # Step 4: Display insights
        if insights:
            print("\n🔍 Key Insights:")
            for insight in insights:
                print(f"   • {insight}")
        
        if anomalies:
            print("\n⚠️ Spending Anomalies:")
            for anomaly in anomalies:
                print(f"   • {anomaly['message']}")
        
        # Step 5: Demo LLM advice (without API key)
        print("\n🤖 AI Financial Advice:")
        print("   (To get personalized advice, provide a Google API key)")
        print("   The system would generate personalized budget recommendations")
        print("   based on your spending patterns and financial goals.")
        
        print("\n✅ Demo completed successfully!")
        print("\n💡 To try with your own receipt:")
        print("   1. Run: python main.py --image your_receipt.jpg")
        print("   2. Or launch web interface: python main.py --web")
        
    except Exception as e:
        print(f"❌ Demo error: {str(e)}")

def demo_components():
    """
    Demo individual components
    """
    print("\n🧪 Component Testing Demo")
    print("=" * 30)
    
    # Test categorizer
    print("\n🏷️ Testing Expense Categorizer:")
    categorizer = ExpenseCategorizer()
    
    test_items = [
        {"name": "Coffee", "quantity": 1, "unit_price": 4.50, "total_price": 4.50},
        {"name": "Milk", "quantity": 1, "unit_price": 3.99, "total_price": 3.99},
        {"name": "Gas", "quantity": 1, "unit_price": 45.00, "total_price": 45.00},
        {"name": "Movie Ticket", "quantity": 2, "unit_price": 12.00, "total_price": 24.00},
        {"name": "Shirt", "quantity": 1, "unit_price": 29.99, "total_price": 29.99}
    ]
    
    categorized = categorizer.categorize_expenses(test_items)
    for item in categorized:
        print(f"   {item['name']} → {item['category']}")
    
    # Test analyzer
    print("\n📊 Testing Spending Analyzer:")
    category_summary = categorizer.get_category_summary(categorized)
    analyzer = SpendingAnalyzer()
    metrics = analyzer.calculate_spending_metrics(category_summary)
    
    print(f"   Total Spending: ${metrics.get('total_spending', 0):.2f}")
    print(f"   Most Expensive Category: {metrics.get('most_expensive_category', 'N/A')}")
    print(f"   Category Diversity: {metrics.get('category_diversity', 0)}")

def main():
    """
    Main demo function
    """
    print("🎯 AI-Powered Receipt Analyzer - Demo Mode")
    print("=" * 60)
    print("This demo showcases the system's capabilities without requiring")
    print("an actual receipt image or API key.")
    print("=" * 60)
    
    # Run main demo
    demo_with_sample_text()
    
    # Run component tests
    demo_components()
    
    print("\n" + "=" * 60)
    print("🎉 Demo completed! Ready to process real receipts?")
    print("\nNext steps:")
    print("1. Install dependencies: pip install -r requirements.txt")
    print("2. Set up Google API key in .env file")
    print("3. Run: python main.py --web")
    print("   or")
    print("3. Run: python main.py --image your_receipt.jpg")
    print("=" * 60)

if __name__ == "__main__":
    main()
