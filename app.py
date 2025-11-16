import streamlit as st  # type: ignore
import sys
import os
try:
    import openai  # type: ignore
except ImportError:
    sys.exit("The 'openai' library is required. Please install it with 'pip install openai'.")
from dotenv import load_dotenv  # type: ignore

# Load environment variables from .env file
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Log & Error Explainer",
    page_icon="🔍",
    layout="wide"
)

# Title and description
st.title("🔍 AI Log & Error Explainer Agent")
st.markdown("Paste your error logs below to get a detailed explanation, root cause analysis, fix suggestions, and sample corrected code.")

# Sidebar for API key configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    api_key_input = st.text_input(
        "OpenAI API Key",
        type="password",
        help="Enter your OpenAI API key. You can also set it as an environment variable OPENAI_API_KEY.",
        value=os.getenv("OPENAI_API_KEY", "")
    )
    
    if api_key_input:
        os.environ["OPENAI_API_KEY"] = api_key_input
    
    st.markdown("---")
    st.markdown("### Model Settings")
    model_name = st.selectbox(
        "Select Model",
        ["gpt-4", "gpt-4-turbo-preview", "gpt-3.5-turbo"],
        index=1
    )
    
    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="Controls randomness. Lower values make responses more deterministic."
    )

# Main content area
log_input = st.text_area(
    "📝 Paste your error logs here:",
    height=200,
    placeholder="Example:\nTraceback (most recent call last):\n  File 'script.py', line 10, in <module>\n    result = 10 / 0\nZeroDivisionError: division by zero"
)

# Analyze button
if st.button("🔎 Analyze Error", type="primary", use_container_width=True):
    if not log_input.strip():
        st.warning("⚠️ Please enter some error logs to analyze.")
    elif not api_key_input and not os.getenv("OPENAI_API_KEY"):
        st.error("❌ Please enter your OpenAI API key in the sidebar.")
    else:
        with st.spinner("🤔 Analyzing error logs..."):
            try:
                # Initialize OpenAI client
                client = openai.OpenAI(api_key=api_key_input or os.getenv("OPENAI_API_KEY"))
                
                # Create the prompt
                prompt = f"""Analyze the following error log and provide a comprehensive explanation. Structure your response in the following format:

**Error Explanation:**
[Explain what the error is in simple terms]

**Root Cause:**
[Explain why this error occurred - the underlying reason]

**Fix:**
[Provide step-by-step instructions on how to fix the error]

**Sample Corrected Code:**
[Provide a code example showing how to fix the issue]

Error Log:
{log_input}
"""
                
                # Call OpenAI API
                response = client.chat.completions.create(
                    model=model_name,
                    messages=[
                        {"role": "system", "content": "You are an expert software engineer and debugging specialist. Analyze error logs and provide clear, actionable solutions."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=temperature,
                    max_tokens=2000
                )
                
                # Extract the response
                analysis = response.choices[0].message.content
                
                # Display the analysis
                st.markdown("---")
                st.markdown("## 📊 Analysis Results")
                st.markdown(analysis)
                
                # Add download button for the analysis
                st.download_button(
                    label="📥 Download Analysis",
                    data=analysis,
                    file_name="error_analysis.md",
                    mime="text/markdown"
                )
                
            except openai.AuthenticationError:
                st.error("❌ Invalid API key. Please check your OpenAI API key.")
            except openai.APIError as e:
                st.error(f"❌ API Error: {str(e)}")
            except Exception as e:
                st.error(f"❌ An error occurred: {str(e)}")

# Example section
with st.expander("📚 Example Error Logs"):
    st.markdown("""
    **Python Error:**
    ```
    Traceback (most recent call last):
      File "script.py", line 10, in <module>
        result = 10 / 0
    ZeroDivisionError: division by zero
    ```
    
    **JavaScript Error:**
    ```
    TypeError: Cannot read property 'name' of undefined
        at processData (app.js:15:25)
        at main (app.js:8:10)
    ```
    
    **Java Error:**
    ```
    Exception in thread "main" java.lang.NullPointerException
        at com.example.Main.process(Main.java:20)
        at com.example.Main.main(Main.java:10)
    ```
    """)

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>AI Log & Error Explainer Agent | Powered by OpenAI</div>",
    unsafe_allow_html=True
)

