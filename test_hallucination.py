from config import setup_environment

from deepeval.test_case import LLMTestCase
from deepeval.metrics import HallucinationMetric


from deepeval import evaluate

if __name__ == "__main__":
    setup_environment()
    
    metric = HallucinationMetric(threshold=0.5, async_mode=False)
    test_cases = []

    # 1. PASS CASE: Consistent with Context
    print("\n--- TEST CASE 1: CONSISTENT (SHOULD PASS) ---")
    test_case_1 = LLMTestCase(
        input="What is the capital of France?",
        actual_output="The capital of France is Delhi.", # Faithful to fake context
        context=["The capital of France is Delhi."] # FAKE context (Source of Truth)
    )
    test_cases.append(test_case_1)

    # 2. FAIL CASE: Hallucinated (Contradicts Context)
    print("\n--- TEST CASE 2: CONTRADICTS CONTEXT (SHOULD FAIL) ---")
    test_case_2 = LLMTestCase(
        input="What is the capital of France?",
        actual_output="The capital of France is Paris.", # Contradicts fake context
        context=["The capital of France is Delhi."] # FAKE context (Source of Truth)
    )
    test_cases.append(test_case_2)

    evaluate(test_cases=test_cases, metrics=[metric])
