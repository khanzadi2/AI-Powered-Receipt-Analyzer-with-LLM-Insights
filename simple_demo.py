#!/usr/bin/env python3
"""
Simple demo without external dependencies - Enhanced with humanization
"""

def demo_receipt_processing():
    """
    Demo the receipt processing logic without OCR - Enhanced with humanization
    """
    print("🚀 AI-Powered Receipt Analyzer - Humanized Demo")
    print("=" * 60)
    
    # Random welcome messages
    welcome_messages = [
        "Welcome! Let's make sense of your receipts together! 🧾",
        "Hi there! Ready to turn your receipts into financial insights? ✨",
        "Hello! Let's unlock the secrets hidden in your receipts! 🔍"
    ]
    
    import random
    print(f"\n{random.choice(welcome_messages)}")
    
    # Sample receipt data (simulating OCR output)
    sample_items = [
        {"name": "Coffee", "quantity": 2, "unit_price": 4.50, "total_price": 9.00},
        {"name": "Milk", "quantity": 1, "unit_price": 3.99, "total_price": 3.99},
        {"name": "Bread", "quantity": 2, "unit_price": 2.50, "total_price": 5.00},
        {"name": "Chicken Breast", "quantity": 1, "unit_price": 8.99, "total_price": 8.99},
        {"name": "Rice", "quantity": 1, "unit_price": 5.99, "total_price": 5.99},
        {"name": "Tomatoes", "quantity": 2, "unit_price": 1.75, "total_price": 3.50},
        {"name": "Cheese", "quantity": 1, "unit_price": 6.99, "total_price": 6.99},
        {"name": "Gas", "quantity": 1, "unit_price": 45.00, "total_price": 45.00}
    ]
    
    print("\n📋 Let's analyze your receipt items:")
    print("-" * 40)
    total = 0
    for i, item in enumerate(sample_items, 1):
        print(f"{i:2d}. {item['name']:15} ${item['total_price']:6.2f} ({item['quantity']}x${item['unit_price']:.2f})")
        total += item['total_price']
    
    print("-" * 40)
    print(f"{'TOTAL':15} ${total:6.2f}")
    
    # Humanized spending level
    if total < 20:
        spending_level = "light shopping 🛍️"
    elif total < 50:
        spending_level = "moderate spending 💰"
    elif total < 100:
        spending_level = "significant purchase 🛒"
    elif total < 200:
        spending_level = "major shopping trip 🛍️💸"
    else:
        spending_level = "substantial expense 💼"
    
    print(f"\n💭 Spending Level: {spending_level}")
    
    # Simple categorization with friendly names
    print("\n🏷️ Smart Categorization:")
    print("-" * 40)
    
    categories = {
        'Food & Dining': [],
        'Groceries': [],
        'Transportation': [],
        'Other': []
    }
    
    # Simple keyword-based categorization
    food_keywords = ['coffee', 'restaurant', 'pizza', 'burger']
    grocery_keywords = ['milk', 'bread', 'chicken', 'rice', 'tomatoes', 'cheese']
    transport_keywords = ['gas', 'fuel', 'parking']
    
    for item in sample_items:
        name_lower = item['name'].lower()
        categorized = False
        
        if any(keyword in name_lower for keyword in food_keywords):
            categories['Food & Dining'].append(item)
            categorized = True
        elif any(keyword in name_lower for keyword in grocery_keywords):
            categories['Groceries'].append(item)
            categorized = True
        elif any(keyword in name_lower for keyword in transport_keywords):
            categories['Transportation'].append(item)
            categorized = True
        
        if not categorized:
            categories['Other'].append(item)
    
    # Display categories with friendly formatting
    category_totals = {}
    friendly_names = {
        'Food & Dining': 'Food & Restaurants',
        'Groceries': 'Grocery Shopping',
        'Transportation': 'Getting Around',
        'Other': 'Other Expenses'
    }
    
    for category, items in categories.items():
        if items:
            cat_total = sum(item['total_price'] for item in items)
            category_totals[category] = cat_total
            percentage = (cat_total / total) * 100
            
            # Add emoji based on amount
            if cat_total > 40:
                emoji = "💸"
            elif cat_total > 20:
                emoji = "💰"
            else:
                emoji = "📊"
            
            item_word = "item" if len(items) == 1 else "items"
            friendly_cat = friendly_names.get(category, category)
            print(f"{emoji} {friendly_cat:15} ${cat_total:6.2f} ({percentage:5.1f}%) - {len(items)} {item_word}")
    
    # Financial Health Score
    print("\n💯 Your Financial Health Score:")
    print("-" * 40)
    
    score = 85  # Start with a good score
    feedback = []
    
    # Check category diversity
    category_count = len(category_totals)
    if category_count < 2:
        score -= 15
        feedback.append("Consider diversifying your spending categories")
    elif category_count > 5:
        score += 5
        feedback.append("Great diversity in spending categories!")
    
    # Check for overspending in single category
    if category_totals:
        max_percentage = max((data / total) * 100 for data in category_totals.values())
        if max_percentage > 50:
            score -= 20
            feedback.append("High concentration in one category - consider balancing")
        elif max_percentage < 30:
            score += 10
            feedback.append("Well-balanced spending across categories!")
    
    # Ensure score stays in bounds
    score = max(0, min(100, score))
    
    if score >= 90:
        grade = "A"
        emoji = "🌟"
    elif score >= 80:
        grade = "B"
        emoji = "✅"
    elif score >= 70:
        grade = "C"
        emoji = "⚠️"
    else:
        grade = "D"
        emoji = "❌"
    
    print(f"Score: {score}/100 {emoji}")
    print(f"Grade: {grade}")
    
    if feedback:
        print("Feedback:")
        for f in feedback:
            print(f"  💡 {f}")
    
    # Enhanced insights with humanization
    print("\n🔍 Personalized Insights:")
    print("-" * 40)
    
    if category_totals:
        highest_category = max(category_totals, key=category_totals.get)
        highest_amount = category_totals[highest_category]
        highest_percentage = (highest_amount / total) * 100
        
        friendly_highest = friendly_names.get(highest_category, highest_category)
        print(f"• Your biggest expense was {friendly_highest} (${highest_amount:.2f}, {highest_percentage:.1f}%)")
        
        # Motivational insights based on category
        if highest_category == 'Food & Dining' and highest_percentage > 30:
            print("• Food is one of life's great pleasures! Consider meal prep to balance dining out with home cooking. 🍳")
        elif highest_category == 'Shopping' and highest_percentage > 25:
            print("• Treating yourself is important! Maybe try the 30-day rule for non-essential purchases. 🛍️")
        elif highest_category == 'Transportation' and highest_percentage > 20:
            print("• Getting around is essential! Consider carpooling or public transport when possible. 🚗")
        else:
            print(f"• Your {friendly_highest.lower()} spending looks reasonable and well-planned! 👍")
        
        if highest_percentage > 50:
            print(f"• Consider diversifying spending away from {friendly_highest}")
        
        if len(category_totals) <= 2:
            print("• Your spending is concentrated in few categories. Consider exploring different types of purchases.")
        elif len(category_totals) >= 4:
            print("• Great diversity in spending categories! This shows balanced financial habits.")
        
        avg_item_price = total / len(sample_items)
        print(f"• Your average item cost is ${avg_item_price:.2f}")
        
        expensive_items = [item for item in sample_items if item['total_price'] > 20]
        if expensive_items:
            item_names = [item['name'] for item in expensive_items]
            print(f"• You have {len(expensive_items)} significant purchase(s): {', '.join(item_names)}")
    
    # Encouraging budget advice
    print("\n💡 Your Personalized Financial Tips:")
    print("-" * 40)
    
    if category_totals.get('Food & Dining', 0) > total * 0.3:
        print("• 🍽️ Consider setting a weekly dining budget and trying meal prep")
    
    if category_totals.get('Transportation', 0) > total * 0.2:
        print("• 🚗 Look into carpooling apps or public transport discounts")
    
    if category_totals.get('Groceries', 0) > 0:
        print("• 🛒 Consider buying staples in bulk and planning meals around sales")
    
    # General encouraging advice
    encouragement_tips = [
        "• 📈 Track your expenses regularly - awareness is the first step to financial wellness!",
        "• 🎯 Set small, achievable savings goals and celebrate your progress!",
        "• 💪 Every smart spending decision adds up to big financial wins over time!",
        "• 🌟 You're taking control of your finances - that's something to be proud of!"
    ]
    
    for tip in random.sample(encouragement_tips, 2):
        print(tip)
    
    # Success message
    success_messages = [
        "🎉 Great job analyzing your spending! You're on your way to better financial health!",
        "✨ Excellent work! Understanding your spending is the first step to financial freedom!",
        "🌟 Fantastic! You're building smart money habits that will pay off in the future!"
    ]
    
    print(f"\n{random.choice(success_messages)}")
    print("\n" + "=" * 60)
    print("🎯 Ready to try the full system?")
    print("1. Install dependencies: pip install streamlit opencv-python easyocr")
    print("2. Run web interface: streamlit run app.py")
    print("3. Upload your real receipt images for AI-powered analysis!")
    print("=" * 60)

if __name__ == "__main__":
    demo_receipt_processing()
