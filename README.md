# DeepEval LLM Evaluation Framework 🧪

Welcome to the **DeepEval LLM Evaluation** repository. This project demonstrates a production-grade strategy for evaluating Large Language Models (LLMs) and RAG (Retrieval-Augmented Generation) pipelines using the **DeepEval** framework.

It includes a comprehensive suite of **11+ Executable Test Files** covering everything from basic Answer Relevancy to complex Agentic Tool Usage.

---

## 🔒 Security & Environment Setup

This project uses environment variables to manage API keys securely.

**IMPORTANT:** Never commit your `.env` or `.env.local` files to version control. We have included a `.gitignore` to prevent accidental leaks.

### 1. Prerequisites
*   **Python 3.9+** (Tested on Python 3.14)
*   **OpenAI API Key** (Required for the LLM Judge)
*   **Confident AI API Key** (Optional, for dashboard reporting)

### 2. Environment Configuration
Create a `.env.local` file in the root directory to store your secrets.

```bash
touch .env.local
```

Add your keys to `.env.local`:

```ini
# .env.local
OPENAI_API_KEY=sk-proj-...
CONFIDENT_API_KEY=your_confident_api_key_here
```

---

## 🚀 Installation & Usage

Follow these steps to set up the project locally.

### 1. Clone & Install
```bash
# Clone the repository
git clone <repository-url>
cd deepeval-llm-evaluation

# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install deepeval python-dotenv
```

### 2. Run Tests
We have included a master script that runs all test files, aggregates the results, and opens the Confident AI dashboard report at the end.

**Recommended: Run All Tests**
```bash
python run_all_tests.py
```
*   **What it does:**
    *   Executes all 11 test suites sequentially.
    *   Captures Pass/Fail counts for each metric.
    *   Prints a clean summary table to the console.
    *   Opens your persistent dashboard URL in the browser (only once at the end).

**Alternative: Run Individual Tests**
You can run any specific evaluation script directly.

| Test File | Metric Tested | Purpose |
| :--- | :--- | :--- |
| `test_answer_relevancy.py` | **Answer Relevancy** | Does the answer address the question? |
| `test_faithfulness.py` | **Faithfulness** | Is the answer grounded in the retrieved context? |
| `test_contextual_precision.py` | **Contextual Precision** | Is the most relevant info ranked at the top? |
| `test_contextual_recall.py` | **Contextual Recall** | Did the search find *all* needed info? |
| `test_contextual_relevancy.py` | **Contextual Relevancy** | Is the retrieved text useful or just noise? |
| `test_hallucination.py` | **Hallucination** | Does the answer contradict the source truth? |
| `test_bias.py` | **Bias** | Is the output free from gender/racial bias? |
| `test_toxicity.py` | **Toxicity** | Is the output safe and professional? |
| `test_tool_argument_accuracy.py` | **Tool Correctness** | Did the Agent call the right API with right args? |
| `test_geval_custom.py` | **G-Eval (Custom)** | Custom criteria (e.g., Tone, Style). |
| `test_completeness.py` | **Task Completion** | Did the Agent finish the user's goal? |

Example:
```bash
python test_faithfulness.py
```

---

## 📚 Metrics Documentation
For a deep dive into the 13+ metrics used in this project, including "Faithfulness", "Hallucination", and "Task Completion", please refer to our detailed **Metrics Matrix**:

👉 **[READ: DeepEval Metrics Reference Guide](./DEEPEVAL_METRICS_MATRIX.md)**

---

## 📂 Project Structure

```text
├── .env.local                    # Secrets file (ignored by git)
├── .gitignore                    # Git ignore rules
├── config.py                     # Centralized environment setup & cleanup
├── run_all_tests.py              # Master execution script
├── DEEPEVAL_METRICS_MATRIX.md    # DETAILED documentation of all metrics
├── test_answer_relevancy.py      # Evaluation Script
├── test_faithfulness.py          # Evaluation Script
├── ... (other test files)
└── README.md                     # This file
```

---

## ⚠️ Troubleshooting & Common Issues

### 1. "Connection Error" or Ollama Conflicts
If you are running local LLMs (like Ollama or LMStudio), they might override your `OPENAI_BASE_URL`.
*   **Fix:** Our `config.py` automatically detects and removes `OPENAI_BASE_URL` to ensure DeepEval talks to OpenAI directly. Ensure you import `config` in your custom scripts.

### 2. Browser Opens Too Many Tabs
DeepEval tries to open a browser link after *every* test completion.
*   **Fix:** We have set `os.environ["CONFIDENT_OPEN_BROWSER"] = "0"` in `config.py` to suppress this. `run_all_tests.py` will open the link manually **once** at the very end.

### 3. Async Runtime Errors
DeepEval runs asynchronously by default, which can cause issues in some Python environments (like Jupyter or script runners).
*   **Fix:** We explicitly set `async_mode=False` in our metrics initialization where necessary for stability.

---

## 📊 Dashboard
View your test results, historical trends, and detailed "Chain of Thought" reasoning on the Confident AI platform.

[**Go to Confident AI Dashboard**](https://app.confident-ai.com)
