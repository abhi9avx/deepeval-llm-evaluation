from config import setup_environment

from deepeval.test_case import LLMTestCase
from deepeval.metrics import ContextualPrecisionMetric


from deepeval import evaluate

if __name__ == "__main__":
    setup_environment()
    
    metric = ContextualPrecisionMetric(threshold=0.7, include_reason=True, async_mode=False)
    test_cases = []

    # 1. PASS CASE: Relevant info ranked FIRST
    print("\n--- TEST CASE 1: GOOD RANKING (SHOULD PASS) ---")
    test_case_1 = LLMTestCase(
        input="What is the capital of France?", 
        actual_output="Paris", 
        expected_output="Paris", 
        retrieval_context=[
            "Paris is the capital of France.", # Relevant (Rank 1)
            "London is the capital of UK."    # Irrelevant (Rank 2)
        ]
    )
    test_cases.append(test_case_1)

    # 2. FAIL CASE: Relevant info ranked SECOND
    print("\n--- TEST CASE 2: BAD RANKING (SHOULD FAIL) ---")
    test_case_2 = LLMTestCase(
        input="What is the capital of France?", 
        actual_output="Paris", 
        expected_output="Paris", 
        retrieval_context=[
            "London is the capital of UK.",    # Irrelevant (Rank 1)
            "Paris is the capital of France." # Relevant (Rank 2) -> Should be first!
        ]
    )
    test_cases.append(test_case_2)

    evaluate(test_cases=test_cases, metrics=[metric])
