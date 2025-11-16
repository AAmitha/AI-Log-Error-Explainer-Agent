# Quick Start Guide - AI Log & Error Explainer Agent

## 🚀 How to Execute the App

### Method 1: Using Command Line (Recommended)

1. **Open PowerShell or Command Prompt**

2. **Navigate to the project folder:**
   ```powershell
   cd "C:\Users\amith\Desktop\Cursor Practise\AI Log & Error Explainer Agent"
   ```

3. **Run the Streamlit app:**
   ```powershell
   streamlit run app.py
   ```

4. **The app will automatically open in your browser** at `http://localhost:8501`

### Method 2: Using Python Directly

```powershell
python -m streamlit run "C:\Users\amith\Desktop\Cursor Practise\AI Log & Error Explainer Agent\app.py"
```

## 📋 Prerequisites

- ✅ Python 3.8 or higher (You have Python 3.12.4)
- ✅ All dependencies installed (Already done!)
- ✅ OpenAI API key configured in `.env` file (Already done!)

## 🧪 Testing the App

### Step 1: Start the App
Run the command above. You should see:
```
You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501
Network URL: http://192.168.x.x:8501
```

### Step 2: Test with Sample Error

Try pasting this Python error:
```
Traceback (most recent call last):
  File "test.py", line 5, in <module>
    result = 10 / 0
ZeroDivisionError: division by zero
```

### Step 3: Click "Analyze Error"
The AI will provide:
- Error Explanation
- Root Cause
- Fix Instructions
- Sample Corrected Code

## 🛠️ Troubleshooting

**App won't start?**
- Make sure you're in the correct directory
- Check that Streamlit is installed: `pip show streamlit`

**API Key Error?**
- The API key is already in `.env` file
- You can also enter it manually in the sidebar

**Port already in use?**
- Streamlit will automatically try a different port
- Or stop other Streamlit apps running

## 📝 Features to Test

1. ✅ Paste different types of errors (Python, JavaScript, Java, etc.)
2. ✅ Try changing the model in the sidebar
3. ✅ Adjust temperature slider
4. ✅ Download analysis results
5. ✅ Check example error logs section

