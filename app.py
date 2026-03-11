import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import openai
import os
from dotenv import load_dotenv
import re

# Load environment variables
load_dotenv()

# Set page configuration
st.set_page_config(
    page_title="Talking Rabbitt - Conversational BI",
    page_icon="🐰",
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
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .insight-box {
        background-color: #f0f8ff;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
        margin: 1rem 0;
    }
    .question-input {
        background-color: #f9f9f9;
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def initialize_openai():
    """Initialize OpenAI client with API key from environment variables"""
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        st.error("⚠️ OpenAI API key not found! Please add it to your .env file.")
        return None
    return openai.OpenAI(api_key=api_key)

def analyze_data_with_llm(df, question, client):
    """
    Use OpenAI LLM to analyze the data and answer the user's question
    """
    # Get dataset information
    dataset_info = f"""
    Dataset Overview:
    - Shape: {df.shape}
    - Columns: {list(df.columns)}
    - Data types: {df.dtypes.to_dict()}
    - Sample data:
    {df.head().to_string()}
    """
    
    # Create the prompt for the LLM
    prompt = f"""
    You are a business intelligence analyst. Analyze the following dataset and answer the user's question.
    
    {dataset_info}
    
    User Question: {question}
    
    Please provide:
    1. A clear, natural language answer to the question
    2. Suggest the best type of visualization (bar chart, line chart, pie chart, etc.)
    3. Specify which columns should be used for the visualization (x-axis, y-axis, color, etc.)
    
    Format your response as follows:
    ANSWER: [Your natural language answer]
    CHART_TYPE: [bar/line/pie/scatter]
    X_AXIS: [column name]
    Y_AXIS: [column name]
    COLOR_COLUMN: [column name or 'none']
    TITLE: [chart title]
    
    Be specific and actionable. Focus on providing insights that would be valuable for business decision-making.
    """
    
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful business intelligence analyst."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.7
        )
        
        return response.choices[0].message.content
    except Exception as e:
        st.error(f"Error communicating with OpenAI: {str(e)}")
        return None

def parse_llm_response(response_text):
    """Parse the LLM response to extract answer and visualization parameters"""
    if not response_text:
        return None, None, None, None, None, None
    
    # Initialize default values
    answer = chart_type = x_axis = y_axis = color_column = title = None
    
    # Parse each component using regex
    patterns = {
        'ANSWER': r'ANSWER:\s*(.*?)(?=\nCHART_TYPE:|$)',
        'CHART_TYPE': r'CHART_TYPE:\s*(.*?)(?=\nX_AXIS:|$)',
        'X_AXIS': r'X_AXIS:\s*(.*?)(?=\nY_AXIS:|$)',
        'Y_AXIS': r'Y_AXIS:\s*(.*?)(?=\nCOLOR_COLUMN:|$)',
        'COLOR_COLUMN': r'COLOR_COLUMN:\s*(.*?)(?=\nTITLE:|$)',
        'TITLE': r'TITLE:\s*(.*?)(?=$)'
    }
    
    for key, pattern in patterns.items():
        match = re.search(pattern, response_text, re.DOTALL | re.IGNORECASE)
        if match:
            value = match.group(1).strip()
            if key == 'ANSWER':
                answer = value
            elif key == 'CHART_TYPE':
                chart_type = value.lower()
            elif key == 'X_AXIS':
                x_axis = value
            elif key == 'Y_AXIS':
                y_axis = value
            elif key == 'COLOR_COLUMN':
                color_column = value if value.lower() != 'none' else None
            elif key == 'TITLE':
                title = value
    
    return answer, chart_type, x_axis, y_axis, color_column, title

def create_visualization(df, chart_type, x_axis, y_axis, color_column, title):
    """Create visualization based on the LLM's suggestion"""
    if not all([chart_type, x_axis, y_axis]):
        return None
    
    # Check if columns exist in dataframe
    if x_axis not in df.columns or y_axis not in df.columns:
        return None
    
    try:
        # Prepare data for visualization
        if chart_type == 'bar':
            if color_column and color_column in df.columns:
                fig = px.bar(df, x=x_axis, y=y_axis, color=color_column, title=title)
            else:
                fig = px.bar(df, x=x_axis, y=y_axis, title=title)
        
        elif chart_type == 'line':
            if color_column and color_column in df.columns:
                fig = px.line(df, x=x_axis, y=y_axis, color=color_column, title=title)
            else:
                fig = px.line(df, x=x_axis, y=y_axis, title=title)
        
        elif chart_type == 'pie':
            fig = px.pie(df, names=x_axis, values=y_axis, title=title)
        
        elif chart_type == 'scatter':
            if color_column and color_column in df.columns:
                fig = px.scatter(df, x=x_axis, y=y_axis, color=color_column, title=title)
            else:
                fig = px.scatter(df, x=x_axis, y=y_axis, title=title)
        
        else:
            # Default to bar chart
            fig = px.bar(df, x=x_axis, y=y_axis, title=title)
        
        # Update layout for better appearance
        fig.update_layout(
            showlegend=True,
            height=500,
            font=dict(size=12)
        )
        
        return fig
    
    except Exception as e:
        st.error(f"Error creating visualization: {str(e)}")
        return None

def main():
    # Header
    st.markdown('<h1 class="main-header">🐰 Talking Rabbitt</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Conversational Business Intelligence - Talk to your data!</p>', unsafe_allow_html=True)
    
    # Initialize OpenAI client
    client = initialize_openai()
    
    # Sidebar for file upload
    with st.sidebar:
        st.header("📁 Data Upload")
        uploaded_file = st.file_uploader("Upload your CSV file", type=['csv'])
        
        if uploaded_file is None:
            st.info("👆 Upload a CSV file to get started")
            # Load sample data if no file is uploaded
            sample_data_path = "sample_sales_data.csv"
            if os.path.exists(sample_data_path):
                df = pd.read_csv(sample_data_path)
                st.success("📊 Using sample sales data")
            else:
                st.error("Sample data not found. Please upload a CSV file.")
                return
        else:
            try:
                df = pd.read_csv(uploaded_file)
                st.success(f"✅ File uploaded successfully! Shape: {df.shape}")
            except Exception as e:
                st.error(f"❌ Error reading file: {str(e)}")
                return
    
    # Main content area
    if 'df' in locals():
        # Dataset Overview
        st.header("📊 Dataset Overview")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Rows", df.shape[0])
        with col2:
            st.metric("Columns", df.shape[1])
        with col3:
            st.metric("Memory Usage", f"{df.memory_usage(deep=True).sum() / 1024:.1f} KB")
        
        # Data Preview
        st.subheader("Data Preview")
        st.dataframe(df.head(10), use_container_width=True)
        
        # Column Information
        with st.expander("📋 Column Details"):
            col_info = pd.DataFrame({
                'Column': df.columns,
                'Data Type': df.dtypes.values,
                'Non-Null Count': df.count().values,
                'Unique Values': df.nunique().values
            })
            st.dataframe(col_info, use_container_width=True)
        
        # Question Input Section
        st.header("💬 Ask Your Question")
        st.markdown('<div class="question-input">', unsafe_allow_html=True)
        
        question = st.text_input(
            "Ask anything about your data:",
            placeholder="e.g., Which region generated the highest revenue in Q1?",
            key="question_input"
        )
        
        example_questions = [
            "Which region has the highest revenue?",
            "Show sales trend by quarter",
            "What is the total revenue by product?",
            "Compare performance across regions",
            "Which quarter performed best?"
        ]
        
        st.write("**Example questions:**")
        for eq in example_questions:
            if st.button(eq, key=eq):
                st.session_state.question_input = eq
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Analyze Button
        if st.button("🔍 Analyze Data", type="primary", use_container_width=True):
            if not question:
                st.warning("⚠️ Please enter a question before analyzing.")
            elif not client:
                st.error("⚠️ OpenAI client not initialized. Please check your API key.")
            else:
                with st.spinner("🤖 Analyzing your data..."):
                    # Get LLM analysis
                    llm_response = analyze_data_with_llm(df, question, client)
                    
                    if llm_response:
                        # Parse the response
                        answer, chart_type, x_axis, y_axis, color_column, title = parse_llm_response(llm_response)
                        
                        # Display results
                        st.header("📈 Analysis Results")
                        
                        # Show the insight
                        if answer:
                            st.markdown('<div class="insight-box">', unsafe_allow_html=True)
                            st.subheader("💡 Insight")
                            st.write(answer)
                            st.markdown('</div>', unsafe_allow_html=True)
                        
                        # Create and display visualization
                        fig = create_visualization(df, chart_type, x_axis, y_axis, color_column, title)
                        if fig:
                            st.subheader("📊 Visualization")
                            st.plotly_chart(fig, use_container_width=True)
                        else:
                            st.warning("⚠️ Could not generate visualization. The data might not be suitable for the suggested chart type.")
                        
                        # Show raw LLM response in expander
                        with st.expander("🔧 Raw Analysis Details"):
                            st.code(llm_response, language="text")
        
        # Footer
        st.markdown("---")
        st.markdown(
            "<div style='text-align: center; color: #666; margin-top: 2rem;'>"
            "🐰 Talking Rabbitt - Making data conversations simple and intuitive"
            "</div>",
            unsafe_allow_html=True
        )

if __name__ == "__main__":
    main()
