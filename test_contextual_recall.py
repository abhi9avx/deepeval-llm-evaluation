from config import setup_environment

from deepeval.test_case import LLMTestCase
from deepeval.metrics import ContextualRecallMetric


from deepeval import evaluate

if __name__ == "__main__":
    setup_environment()
    
    metric = ContextualRecallMetric(threshold=0.7, include_reason=True, async_mode=False)
    test_cases = []

    # 1. PASS CASE: Complete Info
    print("\n--- TEST CASE 1: COMPLETE CONTEXT (SHOULD PASS) ---")
    test_case_1 = LLMTestCase(
        input="What is the capital of France and what is its population?",
        expected_output="The capital of France is Paris and its population is 2.15 million.",
        retrieval_context=["Paris is the capital of France and has a population of 2.15 million."]
    )
    test_cases.append(test_case_1)

    # 2. FAIL CASE: Irrelevant Context
    print("\n--- TEST CASE 2: IRRELEVANT (SHOULD FAIL) ---")
    test_case_2 = LLMTestCase(
        input="What is the capital of France and what is its population?",
        expected_output="The capital of France is Paris and its population is 2.15 million.",
        retrieval_context=["The capital of Germany is Berlin."] # Completely irrelevant to France/Paris
    )
    test_cases.append(test_case_2)

    evaluate(test_cases=test_cases, metrics=[metric])
