# AI-Powered Receipt Analyzer with LLM Insights

An intelligent receipt analysis system that extracts information from receipt images using OCR, categorizes expenses, analyzes spending patterns, and provides personalized budgeting advice via AI.

## 🚀 Features

- **📸 Smart OCR**: Extract text from receipt images using EasyOCR or Tesseract
- **🏷️ Auto Categorization**: Automatically categorize expenses into meaningful groups (Food, Groceries, Transportation, etc.)
- **📊 Spending Analysis**: Detailed breakdown of spending patterns with visualizations
- **🤖 AI Insights**: Get personalized financial advice from Google's Gemini LLM
- **🌐 Web Interface**: User-friendly Streamlit interface for easy interaction
- **📈 Visual Reports**: Interactive charts and graphs for better understanding
- **⚠️ Anomaly Detection**: Identify unusual spending patterns
- **💡 Savings Tips**: AI-generated money-saving recommendations

## 📋 Requirements

- Python 3.8+
- Google API Key (for LLM features)

## 🛠️ Installation

1. **Clone the repository:**
```bash
git clone <repository-url>
cd hackathon-2
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables:**
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your Google API key
GOOGLE_API_KEY=your_gemini_api_key_here
```

## 🎯 Usage

### Method 1: Web Interface (Recommended)

Launch the interactive web interface:

```bash
streamlit run app.py
```

Or use the main script:

```bash
python main.py --web
```

Then open your browser and go to `http://localhost:8501`

### Method 2: Command Line

Process a single receipt image:

```bash
python main.py --image path/to/receipt.jpg
```

With specific OCR method:

```bash
python main.py --image receipt.jpg --ocr tesseract
```

Save results to JSON:

```bash
python main.py --image receipt.jpg --save results.json
```

With API key for AI advice:

```bash
python main.py --image receipt.jpg --api-key YOUR_API_KEY
```

## 🏗️ Project Structure

```
hackathon-2/
├── src/
│   ├── __init__.py
│   ├── image_processor.py      # OCR and image preprocessing
│   ├── data_parser.py          # Receipt data parsing and structuring
│   ├── expense_categorizer.py  # Expense categorization logic
│   ├── spending_analyzer.py    # Spending analysis and insights
│   └── llm_advisor.py         # LLM integration for financial advice
├── app.py                      # Streamlit web application
├── main.py                     # Command-line interface
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
└── README.md                  # This file
```

## 🔧 Core Components

### 1. Image Processing (`src/image_processor.py`)
- Image preprocessing (noise reduction, contrast enhancement)
- OCR text extraction using EasyOCR or Tesseract
- Support for multiple image formats

### 2. Data Parsing (`src/data_parser.py`)
- Extract items, prices, and quantities from OCR text
- Handle OCR errors and clean data
- Parse totals and dates

### 3. Expense Categorization (`src/expense_categorizer.py`)
- Automatic categorization into 10+ categories
- Keyword-based classification
- Category summary generation

### 4. Spending Analysis (`src/spending_analyzer.py`)
- Calculate spending metrics
- Identify spending anomalies
- Generate insights and recommendations
- Create visualization data

### 5. LLM Advisor (`src/llm_advisor.py`)
- Integration with Google Gemini
- Personalized financial advice
- Budget recommendations
- Savings tips generation

## 📊 Categories

The system automatically categorizes expenses into:
- **Food & Dining**: Restaurants, coffee shops, fast food
- **Groceries**: Supermarket items, produce, dairy
- **Transportation**: Gas, parking, public transport
- **Shopping**: Clothing, electronics, accessories
- **Entertainment**: Movies, streaming, games
- **Healthcare**: Medicine, doctor visits
- **Bills & Utilities**: Electricity, water, internet
- **Education**: Books, courses, supplies
- **Personal Care**: Toiletries, grooming
- **Other**: Miscellaneous expenses

## 🎨 Web Interface Features

- **Upload Interface**: Drag-and-drop receipt image upload
- **Real-time Processing**: Live progress updates during analysis
- **Interactive Charts**: Pie charts and bar graphs for spending visualization
- **Category Breakdown**: Detailed view of each spending category
- **AI Insights**: Personalized financial advice display
- **Responsive Design**: Works on desktop and mobile devices

## 🔍 Example Output

```
🧾 RECEIPT ANALYSIS RESULTS
============================================================

📊 SPENDING OVERVIEW:
   Total Spending: $67.43
   Total Items: 8
   Average Item Price: $8.43
   Categories: 3

🏷️ CATEGORY BREAKDOWN:
   Food & Dining: $45.67 (67.8%) - 5 items
   Groceries: $15.76 (23.4%) - 2 items
   Transportation: $6.00 (8.9%) - 1 item

🔍 SPENDING INSIGHTS:
   • Your highest spending category is Food & Dining at $45.67 (67.8% of total spending)
   • Consider reducing spending in Food & Dining or setting a budget limit.

🤖 AI FINANCIAL ADVICE:
   Based on your receipt analysis, your spending shows a strong focus on dining out...
```

## 🛡️ Error Handling

The system includes comprehensive error handling for:
- Invalid image formats
- OCR extraction failures
- API key issues
- Network connectivity problems
- Data parsing errors

## 🧪 Testing

Test the system with sample receipt images:

```bash
# Test with a sample image
python main.py --image test_receipt.jpg --verbose

# Test different OCR methods
python main.py --image test_receipt.jpg --ocr tesseract
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is part of a hackathon submission.

## 🙏 Acknowledgments

- **EasyOCR** and **Tesseract** for OCR capabilities
- **Google Gemini** for AI-powered financial advice
- **Streamlit** for the web interface
- **Plotly** for interactive visualizations

## 📞 Support

For issues or questions:
1. Check the error messages in the console
2. Ensure your API key is correctly set
3. Verify the receipt image is clear and readable
4. Try different OCR methods if extraction fails

---

**Quote for Motivation**: *You don't have to see the whole staircase, just take the first step.*
