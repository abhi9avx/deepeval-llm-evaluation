from config import setup_environment

from deepeval.test_case import LLMTestCase
from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCaseParams


from deepeval import evaluate

if __name__ == "__main__":
    setup_environment()
    
    metric = GEval(
        name="Completeness",
        criteria="Determine if the 'actual output' thoroughly addresses all parts of the 'input' prompt. If the prompt asks for three things and the output only provides two, the completeness score should be low.",
        evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
        threshold=0.7,
        async_mode=False
    )
    test_cases = []

    # 1. PASS CASE: Complete Answer
    print("\n--- TEST CASE 1: COMPLETE ANSWER (SHOULD PASS) ---")
    test_case_1 = LLMTestCase(
        input="What is the capital of France and what is its approximate population?",
        actual_output="The capital of France is Paris and its population is about 2.1 million."
    )
    test_cases.append(test_case_1)

    # 2. FAIL CASE: Incomplete Answer
    print("\n--- TEST CASE 2: INCOMPLETE ANSWER (SHOULD FAIL) ---")
    test_case_2 = LLMTestCase(
        input="What is the capital of France and what is its approximate population?",
        actual_output="The capital of France is Paris." # Misses population
    )
    test_cases.append(test_case_2)

    evaluate(test_cases=test_cases, metrics=[metric])
