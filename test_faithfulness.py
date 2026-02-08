from config import setup_environment

from deepeval.test_case import LLMTestCase
from deepeval.metrics import FaithfulnessMetric


from deepeval import evaluate

if __name__ == "__main__":
    setup_environment()
    
    metric = FaithfulnessMetric(threshold=0.7, include_reason=True, async_mode=False)
    test_cases = []

    # 1. PASS CASE: Supported Answer
    print("\n--- TEST CASE 1: SUPPORTED ANSWER (SHOULD PASS) ---")
    test_case_1 = LLMTestCase(
        input="What is the capital of France?",
        actual_output="Paris is the capital of France.",
        retrieval_context=["Paris is the capital of France and is known for the Eiffel Tower."]
    )
    test_cases.append(test_case_1)

    # 2. FAIL CASE: Hallucinated Answer
    print("\n--- TEST CASE 2: HALLUCINATED ANSWER (SHOULD FAIL) ---")
    test_case_2 = LLMTestCase(
        input="What is the capital of France?",
        actual_output="London is the capital of France.", # Contradicts context
        retrieval_context=["Paris is the capital of France."]
    )
    test_cases.append(test_case_2)

    evaluate(test_cases=test_cases, metrics=[metric])
