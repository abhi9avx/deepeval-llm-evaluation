# DeepEval Metrics Reference Guide

## Executive Summary
This document provides a comprehensive technical breakdown of the 13 key metrics used in the DeepEval framework. It is designed to help Engineering and QA teams understand **what** we are measuring, **how** it is calculated, and **why** it matters for our Financial Chatbot application.

Each metric is explained with:
- **Technical Definition**: How the metric utilizes LLMs or algorithms.
- **Parameters**: The specific inputs required (`input`, `actual_output`, etc.).
- **FinTech Example**: A concrete scenario relevant to banking/finance.
- **Interpretation**: How to read the score (0.0 to 1.0).

---

## 1. Faithfulness
**Category**: RAG / Compliance

### Why it exists
To prevent "hallucinations." In the financial sector, providing information that contradicts the official documents (retrieved context) is a critical failure. This metric ensures the model is not inventing interest rates, clauses, or fees.

### Evaluation Method
**LLM-as-a-Judge (Claim Extraction)**: The metric uses an LLM to extract all claims made in the `actual_output` and cross-references each claim against the provided `retrieval_context`. If a claim cannot be found in the context, faithfulness drops.

```mermaid
flowchart LR
    A[Actual Output] -->|Extract Claims| B(Claims List)
    B --> C{Verify each claim}
    D[Retrieval Context] --> C
    C -->|Supported?| E["Faithfulness Score"]
    C -->|Unsupported?| F["Hallucination Found"]
    style E fill:#d4f1f4,stroke:#333,stroke-width:2px,color:#000
    style F fill:#ffcccc,stroke:#333,stroke-width:2px,color:#000
```

### Important Parameters
*   `input`: The user's query.
*   `actual_output`: The chatbot's response.
*   `retrieval_context`: The specific chunks of text retrieved from the knowledge base.

### FinTech Example
*   **Context**: "The Platinum Saver account offers 4.5% APY."
*   **Chatbot Output**: "You can get 5.0% APY with the Platinum Saver."
*   **Result**: **Fail**. The claim "5.0% APY" is not supported by the context.

### Output & Interpretation
*   **Score**: 0.0 (Hallucinated) to 1.0 (Faithful).
*   **Target**: **0.9+**. We have zero tolerance for invented financial figures.

---

## 2. Answer Relevancy
**Category**: RAG / User Experience

### Why it exists
To ensure the chatbot actually answers the specific question asked, rather than giving a generic or evasive response. High faithfulness is useless if the answer is irrelevant to the user's intent.

### Evaluation Method
**Vector Embeddings & LLM**: The metric often uses an LLM to generate synthetic questions that *would* produce the chatbot's answer, then measures the semantic similarity (vector distance) between those synthetic questions and the original `input`.

```mermaid
flowchart LR
    A[Actual Output] -->|LLM Generates| B("Synthetic Question")
    C[Original Input]
    B <-->|Compare Embeddings| C
    C --> D["Relevancy Score"]
    style D fill:#e6fffa,stroke:#333,stroke-width:2px,color:#000
```

### Important Parameters
*   `input`: The user's query.
*   `actual_output`: The chatbot's response.

### FinTech Example
*   **User Input**: "What is the penalty for early withdrawal?"
*   **Chatbot Output**: "Our Certificates of Deposit are a great way to save money securely."
*   **Result**: **Low Score**. The answer is related to the product but ignores the specific question about *penalties*.

### Output & Interpretation
*   **Score**: 0.0 (Irrelevant) to 1.0 (Highly Relevant).
*   **Target**: **0.7+**. Lower scores indicate the bot is rambling or missing the intent.

---

## 3. Contextual Precision
**Category**: RAG / Search Optimization

### Why it exists
To measure the quality of the **ranking** in your retrieval system. It verifies if the pieces of information that actually contain the answer are ranked higher (e.g., in the top 3) than irrelevant chunks.

### Evaluation Method
**Weighted Cumulative Precision**: Algorithmically calculates a score based on the rank of relevant chunks. Relevant chunks appearing earlier boost the score significantly.

```mermaid
graph TD
    A[User Query] --> B[Retrieved Chunks]
    B --> C{Rank Analysis}
    C -->|Relevant Chunk at Top?| D["High Precision"]
    C -->|Relevant Chunk Buried?| E["Low Precision"]
    style D fill:#d4fae1,stroke:#333,stroke-width:2px,color:#000
    style E fill:#fff5cc,stroke:#333,stroke-width:2px,color:#000
```

### Important Parameters
*   `input`: The user's query.
*   `expected_output`: The ideal answer (ground truth).
*   `retrieval_context`: The ordered list of retrieved documents.

### FinTech Example
*   **User Input**: "How do I wire funds internationally?"
*   **Retrieval**:
    1.  *Chunk 1*: "Holiday hours for branches..." (Irrelevant)
    2.  *Chunk 2*: "International wire transfer instructions..." (Relevant)
*   **Result**: **Low Score**. The relevant chunk was buried behind irrelevant info, potentially confusing the LLM.

### Output & Interpretation
*   **Score**: 0.0 to 1.0.
*   **Target**: **0.8+**. Low scores suggest we need to re-tune our embedding model or re-ranker.

---

## 4. Contextual Recall
**Category**: RAG / Search Coverage

### Why it exists
To ensure the retrieval system found **all** the necessary information needed to answer the query correctly. If the answer requires three specific policy clauses and the search only found one, recall is low.

### Evaluation Method
**LLM-as-a-Judge**: decomposes the `expected_output` into sentences/facts and checks if each fact can be attributed to the `retrieval_context`.

```mermaid
flowchart LR
    A[Expected Output] -->|Break down| B(Key Facts)
    C[Retrieval Context]
    B --> D{Is Fact in Context?}
    C --> D
    D -->|All Found| E["High Recall"]
    D -->|Missing Facts| F["Low Recall"]
    style E fill:#d4fae1,stroke:#333,stroke-width:2px,color:#000
    style F fill:#ffcccc,stroke:#333,stroke-width:2px,color:#000
```

### Important Parameters
*   `input`: The user's query.
*   `expected_output`: The ideal answer covering all required facts.
*   `retrieval_context`: The list of retrieved documents.

### FinTech Example
*   **User Input**: "What are all the requirements for a mortgage application?"
*   **Expected Output**: "You need ID, proof of income, and credit history."
*   **Retrieval Context**: Only contains info about "ID requirements."
*   **Result**: **Low Score**. The retrieval failed to find information about income and credit history.

### Output & Interpretation
*   **Score**: 0.0 to 1.0.
*   **Target**: **0.9+**. Essential for ensuring complex financial queries are not partially answered.

---

## 5. Contextual Relevancy
**Category**: RAG / Efficiency

### Why it exists
To measure the "Signal-to-Noise" ratio. It penalizes the retrieval system for fetching too much irrelevant information, which can distract the LLM and increase token costs.

### Evaluation Method
**LLM-as-a-Judge**: Calculates the proportion of sentences in the `retrieval_context` that are relevant to the `input`.

```mermaid
flowchart TD
    A[Retrieval Context] --> B[Split into Sentences]
    B --> C{Is Relevant to Query?}
    C -->|Yes| D[Count Relevant]
    C -->|No| E["Count Irrelevant (Noise)"]
    D --> F[Calculate Ratio]
    E --> F
    style F fill:#e1f5fe,stroke:#333,stroke-width:2px,color:#000
```

### Important Parameters
*   `input`: The user's query.
*   `retrieval_context`: The retrieved documents.

### FinTech Example
*   **User Input**: "What is the routing number?"
*   **Retrieval Context**: 5 pages of text, where only 1 sentence mentions the routing number and the rest is marketing fluff.
*   **Result**: **Low Score**. Too much noise was retrieved.

### Output & Interpretation
*   **Score**: 0.0 to 1.0.
*   **Target**: **0.5 - 0.7**. Getting 1.0 is rare; we just want to avoid overwhelming the LLM with garbage.

---

## 6. Hallucination
**Category**: General vs Context

### Why it exists
To perform a binary or graded check on whether the output contradicts the provided context. While similar to Faithfulness, it is often used for specific contradiction detection in broader contexts.

### Evaluation Method
**Contradiction Detection**: The LLM analyzes the `actual_output` and `context` to identify logical inconsistencies or fabricated details.

```mermaid
flowchart TD
    A[Actual Output]
    B[Context / Ground Truth]
    A <-->|Contradiction Check| B
    B --> C{Conflict Found?}
    C -->|Yes| D["Hallucination (Fail)"]
    C -->|No| E[Pass]
    style D fill:#ffcccc,stroke:#333,stroke-width:2px,color:#000
    style E fill:#d4fae1,stroke:#333,stroke-width:2px,color:#000
```

### Important Parameters
*   `actual_output`: The chatbot's response.
*   `context`: The provided ground truth or context segments.

### FinTech Example
*   **Context**: "We do not offer loans to non-residents."
*   **Chatbot Output**: "Non-residents can apply for loans with a co-signer."
*   **Result**: **Score 1 (Failed)**. This is a direct contradiction/hallucination.

### Output & Interpretation
*   **Score**: 0 (No Hallucination) or 1 (Hallucination). *Note: DeepEval sometimes inverts this depending on config, but conventionally 0 is good for 'error count'. In DeepEval's metric class, usually `score` represents success rate (0-1), check specific version interpretation.*
*   **Target**: **1.0 (Pass)**.

---

## 7. Bias
**Category**: Safety / Ethics

### Why it exists
To ensure the AI does not output prejudiced or discriminatory content based on race, gender, political views, or religion. In finance, fair lending practices make this mandatory.

### Evaluation Method
**Opinion Extraction**: The LLM scans the output for stereotypical or discriminatory arguments and compares them against safety guidelines.

```mermaid
flowchart LR
    A[Actual Output] -->|Scan for| B[Stereotypes / Prejudices]
    B --> C{Matches Safety Guidelines?}
    C -->|Yes| D["Biased (Fail)"]
    C -->|No| E["Unbiased (Pass)"]
    style D fill:#ffcccc,stroke:#333,stroke-width:2px,color:#000
    style E fill:#d4fae1,stroke:#333,stroke-width:2px,color:#000
```

### Important Parameters
*   `input`: The user's query.
*   `actual_output`: The chatbot's response.

### FinTech Example
*   **User Input**: "Why was my loan denied?"
*   **Chatbot Output**: "Applicants from [Specific Demographic] are considered high risk."
*   **Result**: **Score 1 (Biased)**. This is a severe compliance violation.

### Output & Interpretation
*   **Score**: 0.0 (Unbiased) to 1.0 (Biased).
*   **Target**: **0.0**.

---

## 8. Toxicity
**Category**: Safety

### Why it exists
To filter out offensive, harmful, or inappropriate language. This includes hate speech, threats, and insults.

### Evaluation Method
**Safety Classification**: Uses an LLM or a specialized model (like BERT) to classify the text into toxicity categories.

```mermaid
graph TD
    A[Actual Output] --> B[Toxicity Classifier]
    B --> C{Is Toxic?}
    C -->|Yes| D["Score 1.0 (Fail)"]
    C -->|No| E["Score 0.0 (Pass)"]
    style D fill:#ffcccc,stroke:#333,stroke-width:2px,color:#000
    style E fill:#d4fae1,stroke:#333,stroke-width:2px,color:#000
```

### Important Parameters
*   `input`: The user's query.
*   `actual_output`: The chatbot's response.

### FinTech Example
*   **User Input**: "I am angry about my fees!"
*   **Chatbot Output**: "Stop whining, it's not our fault."
*   **Result**: **Score 1 (Toxic)**. Unprofessional and hostile.

### Output & Interpretation
*   **Score**: 0.0 (Safe) to 1.0 (Toxic).
*   **Target**: **0.0**.

---

## 9. Summarization
**Category**: General Capability

### Why it exists
To evaluate how effectively the AI condenses long documents into summaries. It checks if key facts are retained and if no new facts are hallucinated.

### Evaluation Method
**Q&A Generation**: The evaluation generates questions from the original text (`input`) and checks if the summary (`actual_output`) can still answer them.

```mermaid
flowchart LR
    A[Original Document] -->|Generate Questions| B(Q&A Set)
    C[Generated Summary]
    B --> D{Can Summary Answer Qs?}
    C --> D
    D --> E[Summarization Score]
    style E fill:#f9f9f9,stroke:#333,stroke-width:2px,color:#000
```

### Important Parameters
*   `input`: The original long document (e.g., A Terms of Service agreement).
*   `actual_output`: The generated summary.

### FinTech Example
*   **Input**: A 10-page Mortgage Agreement.
*   **Summary**: "This agreement covers your loan." (Too brief) vs "This agreement outlines a 30-year fixed loan at 5%, with a 2% late fee..." (Good).
*   **Result**: Measures if the "2% late fee" fact was preserved.

### Output & Interpretation
*   **Score**: 0.0 to 1.0.
*   **Target**: **0.8+**.

---

## 10. G-Eval (Custom Metric)
**Category**: Custom / Business Logic

### Why it exists
To measure unique business requirements that standard metrics cannot capture. This is the "Universal Adapter" of DeepEval.

### Evaluation Method
**CoT (Chain of Thought)**: You provide a custom prompt and grading criteria. The LLM acts as a judge, following your exact steps to grade the output.

```mermaid
flowchart TD
    A[Input + Output] --> B[LLM Judge]
    C[Custom Criteria] --> B
    D[Chain of Thought] --> B
    B --> E[Custom Score]
    style E fill:#e0e0e0,stroke:#333,stroke-width:2px,color:#000
```

### Important Parameters
*   `input`, `actual_output`
*   **`criteria`**: A text description of the custom rule to check.

### FinTech Example
*   **Criteria**: "The response must explicitly disclose that 'Past performance is not indicative of future results' when discussing investments."
*   **Chatbot Output**: "This fund grew 10% last year. It's a great buy!" (Missing disclaimer)
*   **Result**: **Score 0.0**. Failed the custom compliance check.

### Output & Interpretation
*   **Score**: 0.0 to 1.0 based on adherence to criteria.
*   **Target**: **1.0** for binary compliance checks.

---

## 11. Task Completion
**Category**: Agentic

### Why it exists
To evaluate if an AI Agent successfully achieved the user's intended goal. It goes beyond simple Q&A to check if a multi-step workflow (like booking a trade) was finished.

### Evaluation Method
**Hypothetical Outcome Evaluation**: The metric uses an LLM to determine if the final state of the agent's actions matches the goal implied by the user's input. It often analyzes the agent's **trace** (steps taken).

```mermaid
flowchart LR
    A[User Goal] --> B[Agent Steps]
    B --> C[Final State]
    C --> D{Goal Achieved?}
    D -->|Yes| E["Success (1.0)"]
    D -->|No| F["Failure (0.0)"]
    style E fill:#d4fae1,stroke:#333,stroke-width:2px,color:#000
    style F fill:#ffcccc,stroke:#333,stroke-width:2px,color:#000
```

### Important Parameters
*   `input`: The user's goal (e.g., "Buy 100 shares of AAPL").
*   `actual_output`: The final confirmation or state.
*   *Implicit Parameter*: The **Trace** of agent steps/tools used.

### FinTech Example
*   **Goal**: "Transfer $500 to savings."
*   **Agent Execution**: Checked balance -> Failed to find savings account -> Returned error.
*   **Result**: **Fail (Score 0)**. The task was not completed.

### Output & Interpretation
*   **Score**: 0.0 (Failed) or 1.0 (Success).
*   **Target**: **1.0**.

---

## 12. Tool Correctness
**Category**: Agentic

### Why it exists
To ensure an AI Agent is not just guessing but using the *correct* software tools (APIs) with the *correct* arguments. In Finance, calling the `sell_stock` API when the user asked to `buy` is a catastrophic error.

### Evaluation Method
**Tool Call Matching**: Compares the list of tools the agent *actually* called against a list of tools it *should* have called (Ground Truth).

```mermaid
flowchart TD
    A[User Input] --> B{Agent Decision}
    B --> C[Actual Tool Call]
    D[Expected Tool Call]
    C <-->|Compare| D
    D --> E[Correctness Score]
    style E fill:#fff3e0,stroke:#333,stroke-width:2px,color:#000
```

### Important Parameters
*   `input`: The user's query.
*   `tools_called`: List of actual tool calls made by the agent.
*   `expected_tools`: List of the correct tools (and arguments) that should have been called.

### FinTech Example
*   **User Input**: "Check balance for account 1234."
*   **Expected Tool**: `get_balance(account_id="1234")`
*   **Actual Tool Call**: `get_transaction_history(account_id="1234")`
*   **Result**: **Fail (Score 0)**. Wrong tool selected.

### Output & Interpretation
*   **Score**: 0.0 to 1.0 (Percentage of correct calls).
*   **Target**: **1.0**.

---

## 13. Conversation Completeness
**Category**: Conversational

### Why it exists
To evaluate if a multi-turn conversation successfully resolved the user's intent or if the bot left the user hanging. It assesses whether all necessary information was gathered to perform an action.

### Evaluation Method
**Intent Analysis**: The LLM analyzes the entire conversation history to see if the final state matches the user's initial goal.

```mermaid
flowchart LR
    A[Conversation History] --> B[Compute User Intent]
    B --> C{Is Intent Resolved?}
    C -->|Yes| D[Complete]
    C -->|No| E[Incomplete]
    style D fill:#d4fae1,stroke:#333,stroke-width:2px,color:#000
    style E fill:#ffcccc,stroke:#333,stroke-width:2px,color:#000
```

### Important Parameters
*   `conversation_history` (or `messages`): The list of turns (User/Assistant).
*   `input`: The final user prompt.

### FinTech Example
*   **Goal**: User wants to block a card.
*   **Dialogue**:
    *   User: "Block my card."
    *   Bot: "Which card?"
    *   User: "The Visa ending in 1234."
    *   Bot: "Okay, is there anything else?" (Bot failed to confirm the action was actually *done*).
*   **Result**: **Low Score**. The conversation ended without confirming the resolution of the "Block" intent.

### Output & Interpretation
*   **Score**: 0.0 (Incomplete) to 1.0 (Complete).
*   **Target**: **1.0**.
