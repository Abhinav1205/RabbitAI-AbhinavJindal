# 🐰 Talking Rabbitt - Conversational Business Intelligence

A powerful AI-driven business intelligence tool that allows you to have natural language conversations with your data. Simply upload a CSV file and ask questions in plain English to get instant insights and visualizations.

## ✨ Features

- **📊 Easy Data Upload**: Upload any CSV file with a simple drag-and-drop interface
- **💬 Natural Language Queries**: Ask questions in plain English (e.g., "Which region generated the highest revenue?")
- **🤖 AI-Powered Analysis**: Uses OpenAI's GPT models to analyze your data intelligently
- **📈 Automatic Visualizations**: Get dynamic charts and graphs based on your questions
- **🔍 Data Preview**: Explore your dataset with detailed column information
- **🎯 Beginner Friendly**: Clean, intuitive interface designed for users of all skill levels

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- OpenAI API key (get one from [platform.openai.com](https://platform.openai.com/api-keys))

### Installation

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd Talking Rabbitt
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key**
   ```bash
   # Copy the example environment file
   cp .env.example .env
   
   # Edit the .env file and add your API key
   # OPENAI_API_KEY=your_actual_api_key_here
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

The application will automatically open in your web browser at `http://localhost:8501`

## 📋 Usage Guide

### Step 1: Upload Your Data
- Use the sidebar to upload a CSV file
- The app includes sample sales data to get you started immediately

### Step 2: Explore Your Dataset
- View dataset overview with row/column counts
- Preview the first 10 rows of your data
- Check column details and data types

### Step 3: Ask Questions
Type natural language questions like:
- "Which region has the highest revenue?"
- "Show sales trend by quarter"
- "What is the total revenue by product?"
- "Compare performance across regions"
- "Which quarter performed best?"

### Step 4: Get Insights
- Receive clear, natural language answers
- View automatically generated visualizations
- Explore detailed analysis breakdowns

## 📊 Sample Data Structure

The included `sample_sales_data.csv` contains:
- **Region**: Geographic sales regions (North, South, East, West)
- **Product**: Product categories (Laptop, Desktop, Tablet)
- **Revenue**: Sales revenue figures
- **Quarter**: Quarterly time periods (Q1, Q2, Q3, Q4)
- **Sales_Rep**: Sales representative names

## 🛠️ Technology Stack

- **Frontend**: Streamlit (Python web framework)
- **Data Processing**: Pandas
- **Visualization**: Plotly
- **AI Integration**: OpenAI API (GPT-3.5-turbo)
- **Environment Management**: python-dotenv

## 📁 Project Structure

```
Talking Rabbitt/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── sample_sales_data.csv # Sample dataset
└── README.md             # This file
```

## 🌐 Deployment Options

### Streamlit Community Cloud (Recommended)

1. **Create a GitHub repository**
   - Upload all project files to GitHub
   - Make sure to include `requirements.txt`

2. **Deploy to Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Connect your GitHub account
   - Select your repository
   - Configure environment variables:
     - Add `OPENAI_API_KEY` with your actual API key
   - Click "Deploy"

3. **Your app will be live** at a URL like `https://your-app.streamlit.app`

### Other Deployment Options

- **Heroku**: Use the Streamlit Heroku template
- **AWS/GCP/Azure**: Deploy as a containerized application
- **VPS**: Run on any cloud server with Python installed

## 🔧 Configuration

### Environment Variables

Create a `.env` file with the following variables:

```bash
# Required: OpenAI API Key
OPENAI_API_KEY=your_openai_api_key_here
```

### Customization

You can easily customize the application by modifying:
- **Chart types**: Add new visualization types in the `create_visualization()` function
- **UI styling**: Update the CSS in the `st.markdown()` blocks
- **LLM prompts**: Modify the prompt template in `analyze_data_with_llm()`

## 🐛 Troubleshooting

### Common Issues

1. **"OpenAI API key not found"**
   - Make sure your `.env` file is in the same directory as `app.py`
   - Verify the API key is correctly set without quotes

2. **"Error reading file"**
   - Ensure your CSV file is properly formatted
   - Check that the file has valid headers

3. **"Could not generate visualization"**
   - The LLM might suggest incompatible columns
   - Try rephrasing your question
   - Check that the suggested columns exist in your dataset

4. **"Streamlit not found"**
   - Make sure you installed the requirements: `pip install -r requirements.txt`

### Getting Help

- Check the [Streamlit documentation](https://docs.streamlit.io/)
- Review the [OpenAI API documentation](https://platform.openai.com/docs)
- Open an issue on the project repository

## 🎯 Example Use Cases

### Business Analysis
- Sales performance analysis
- Regional comparison studies
- Product revenue tracking
- Quarterly trend analysis

### Data Exploration
- Quick dataset insights
- Anomaly detection
- Pattern recognition
- Summary statistics

### Reporting
- Automated chart generation
- Executive summaries
- KPI tracking
- Performance dashboards

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- [Streamlit](https://streamlit.io/) for the amazing web framework
- [OpenAI](https://openai.com/) for the powerful AI capabilities
- [Plotly](https://plotly.com/) for beautiful visualizations
- [Pandas](https://pandas.pydata.org/) for efficient data manipulation

---

**🐰 Talking Rabbitt - Making data conversations simple and intuitive!**

For questions or support, please open an issue on the project repository.
