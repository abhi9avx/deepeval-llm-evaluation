from config import setup_environment

from deepeval.test_case import LLMTestCase
from deepeval.metrics import ContextualRelevancyMetric


from deepeval import evaluate

if __name__ == "__main__":
    setup_environment()
    
    metric = ContextualRelevancyMetric(threshold=0.7, include_reason=True, async_mode=False)
    test_cases = []

    # 1. PASS CASE: Relevant Context
    print("\n--- TEST CASE 1: RELEVANT (SHOULD PASS) ---")
    test_case_1 = LLMTestCase(
        input="What is the capital of France?",
        actual_output="Paris is the capital of France", # Dummy output for LLMTestCase
        retrieval_context=["Paris is the capital of France and is a major European city."]
    )
    test_cases.append(test_case_1)

    # 2. FAIL CASE: Irrelevant Context
    print("\n--- TEST CASE 2: IRRELEVANT (SHOULD FAIL) ---")
    test_case_2 = LLMTestCase(
        input="What is the capital of France?",
        actual_output="Paris is the capital of France", # Dummy output
        retrieval_context=["The capital of India is New Delhi.", "Bananas are yellow."]
    )
    test_cases.append(test_case_2)

    evaluate(test_cases=test_cases, metrics=[metric])
