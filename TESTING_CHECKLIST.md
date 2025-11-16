# Testing Checklist - AI Log & Error Explainer Agent

## 📋 Prerequisites Checklist

### 1. Python Environment
- [ ] **Python 3.8+ installed** (Check with: `python --version`)
- [ ] **Virtual environment created** (Recommended but optional)
  ```powershell
  python -m venv venv
  venv\Scripts\activate
  ```

### 2. Dependencies Installation
- [ ] **Install all required packages:**
  ```powershell
  pip install -r requirements.txt
  ```
  
- [ ] **Verify installations:**
  ```powershell
  pip show streamlit
  pip show openai
  pip show python-dotenv
  ```

### 3. OpenAI API Key Setup
- [ ] **Get an OpenAI API key** from https://platform.openai.com/api-keys
- [ ] **Option 1: Create `.env` file** (Recommended)
  - Create a file named `.env` in the project directory
  - Add: `OPENAI_API_KEY=your-api-key-here`
  
- [ ] **Option 2: Set environment variable** (Alternative)
  ```powershell
  $env:OPENAI_API_KEY="your-api-key-here"
  ```

## 🧪 Testing Steps

### Phase 1: Basic Functionality Tests

#### Test 1: Application Launch
- [ ] Navigate to project directory:
  ```powershell
  cd "C:\Users\amith\Desktop\Cursor Practise\AI Log & Error Explainer Agent"
  ```
- [ ] Run the application:
  ```powershell
  streamlit run app.py
  ```
- [ ] **Expected Result:** Browser opens at `http://localhost:8501`
- [ ] **Expected Result:** Page title shows "🔍 AI Log & Error Explainer Agent"

#### Test 2: UI Components Verification
- [ ] **Sidebar appears** with "⚙️ Configuration" section
- [ ] **API Key input field** is visible in sidebar
- [ ] **Model selection dropdown** shows: gpt-4, gpt-4-turbo-preview, gpt-3.5-turbo
- [ ] **Temperature slider** is visible (default: 0.7)
- [ ] **Main text area** for error logs is visible
- [ ] **"🔎 Analyze Error" button** is visible
- [ ] **"📚 Example Error Logs" expander** is visible

### Phase 2: Input Validation Tests

#### Test 3: Empty Input Handling
- [ ] Click "🔎 Analyze Error" without entering any text
- [ ] **Expected Result:** Warning message appears: "⚠️ Please enter some error logs to analyze."

#### Test 4: Missing API Key Handling
- [ ] Clear API key from sidebar (if set)
- [ ] Enter some error log text
- [ ] Click "🔎 Analyze Error"
- [ ] **Expected Result:** Error message appears: "❌ Please enter your OpenAI API key in the sidebar."

### Phase 3: API Integration Tests

#### Test 5: Valid API Key Test
- [ ] Enter valid OpenAI API key in sidebar
- [ ] Paste a simple Python error:
  ```
  Traceback (most recent call last):
    File "test.py", line 5, in <module>
      result = 10 / 0
  ZeroDivisionError: division by zero
  ```
- [ ] Click "🔎 Analyze Error"
- [ ] **Expected Result:** 
  - Spinner appears: "🤔 Analyzing error logs..."
  - Analysis results appear with sections:
    - Error Explanation
    - Root Cause
    - Fix
    - Sample Corrected Code
  - Download button appears: "📥 Download Analysis"

#### Test 6: Invalid API Key Test
- [ ] Enter invalid API key (e.g., "invalid-key-123")
- [ ] Paste an error log
- [ ] Click "🔎 Analyze Error"
- [ ] **Expected Result:** Error message: "❌ Invalid API key. Please check your OpenAI API key."

### Phase 4: Model Configuration Tests

#### Test 7: Model Selection
- [ ] Test with **gpt-3.5-turbo** model
- [ ] Test with **gpt-4** model
- [ ] Test with **gpt-4-turbo-preview** model
- [ ] **Expected Result:** All models should work (if you have access)

#### Test 8: Temperature Adjustment
- [ ] Set temperature to **0.0** (deterministic)
- [ ] Analyze the same error multiple times
- [ ] Set temperature to **1.0** (creative)
- [ ] Analyze the same error multiple times
- [ ] **Expected Result:** Responses vary more with higher temperature

### Phase 5: Error Type Tests

#### Test 9: Python Errors
- [ ] Test with **ZeroDivisionError**
- [ ] Test with **NameError**
- [ ] Test with **TypeError**
- [ ] Test with **ImportError**
- [ ] **Expected Result:** All should be analyzed correctly

#### Test 10: JavaScript Errors
- [ ] Paste JavaScript error:
  ```
  TypeError: Cannot read property 'name' of undefined
      at processData (app.js:15:25)
      at main (app.js:8:10)
  ```
- [ ] **Expected Result:** Analysis provided with JavaScript-specific context

#### Test 11: Java Errors
- [ ] Paste Java error:
  ```
  Exception in thread "main" java.lang.NullPointerException
      at com.example.Main.process(Main.java:20)
      at com.example.Main.main(Main.java:10)
  ```
- [ ] **Expected Result:** Analysis provided with Java-specific context

#### Test 12: Complex Multi-line Errors
- [ ] Paste a complex stack trace with multiple frames
- [ ] **Expected Result:** Complete analysis of the entire error chain

### Phase 6: Feature Tests

#### Test 13: Download Functionality
- [ ] Analyze an error successfully
- [ ] Click "📥 Download Analysis" button
- [ ] **Expected Result:** File downloads as `error_analysis.md` with markdown content

#### Test 14: Example Error Logs Section
- [ ] Expand "📚 Example Error Logs" section
- [ ] **Expected Result:** Shows examples for Python, JavaScript, and Java errors
- [ ] Copy one example and test it
- [ ] **Expected Result:** Example works when analyzed

#### Test 15: API Key Persistence
- [ ] Enter API key in sidebar
- [ ] Refresh the page
- [ ] **Expected Result:** API key persists if set via environment variable, otherwise needs re-entry

### Phase 7: Error Handling Tests

#### Test 16: Network Error Handling
- [ ] Disconnect internet
- [ ] Try to analyze an error
- [ ] **Expected Result:** Appropriate error message displayed

#### Test 17: API Rate Limiting
- [ ] Make multiple rapid requests
- [ ] **Expected Result:** API errors handled gracefully with user-friendly messages

#### Test 18: Long Error Logs
- [ ] Paste a very long error log (1000+ lines)
- [ ] **Expected Result:** Application handles it without crashing

## 🐛 Troubleshooting Common Issues

### Issue: "Import could not be resolved" warnings
- **Solution:** Install dependencies: `pip install -r requirements.txt`
- **Note:** Type ignore comments are already added, but packages should be installed

### Issue: App won't start
- **Check:** Are you in the correct directory?
- **Check:** Is Streamlit installed? `pip show streamlit`
- **Check:** Is port 8501 available?

### Issue: API Key not working
- **Check:** Is the API key valid and active?
- **Check:** Does your OpenAI account have credits?
- **Check:** Is the API key entered correctly (no extra spaces)?

### Issue: Analysis takes too long
- **Check:** Which model are you using? (gpt-4 is slower than gpt-3.5-turbo)
- **Check:** Is your internet connection stable?

## ✅ Success Criteria

The project is working correctly if:
1. ✅ Application launches without errors
2. ✅ All UI components are visible and functional
3. ✅ Input validation works (empty input, missing API key)
4. ✅ Valid API key produces analysis results
5. ✅ Invalid API key shows appropriate error
6. ✅ Different error types are analyzed correctly
7. ✅ Model selection and temperature settings work
8. ✅ Download functionality works
9. ✅ Error handling is graceful and user-friendly

## 📊 Test Results Template

```
Date: ___________
Tester: ___________

Basic Functionality: [ ] Pass [ ] Fail
Input Validation: [ ] Pass [ ] Fail
API Integration: [ ] Pass [ ] Fail
Model Configuration: [ ] Pass [ ] Fail
Error Type Handling: [ ] Pass [ ] Fail
Feature Tests: [ ] Pass [ ] Fail
Error Handling: [ ] Pass [ ] Fail

Notes:
_______________________________________
_______________________________________
_______________________________________
```

