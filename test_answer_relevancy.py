from config import setup_environment

from typing import List
from deepeval.test_case import LLMTestCase
from deepeval.metrics import AnswerRelevancyMetric


from deepeval import evaluate

if __name__ == "__main__":
    setup_environment()
    
    metric = AnswerRelevancyMetric(
        threshold=0.7,
        include_reason=True, 
        async_mode=False
    )
    test_cases = []

    # 1. PASS CASE: Relevant Answer
    print("\n--- TEST CASE 1: RELEVANT ANSWER (SHOULD PASS) ---")
    test_case_1 = LLMTestCase(
        input="What is the capital of France?",
        actual_output="The capital of France is Paris.",
        retrieval_context=["France’s capital city is Paris."]
    )
    test_cases.append(test_case_1)

    # 2. FAIL CASE: Irrelevant Answer
    print("\n--- TEST CASE 2: IRRELEVANT ANSWER (SHOULD FAIL) ---")
    test_case_2 = LLMTestCase(
        input="What is the capital of France?",
        actual_output="I love eating pizza on weekends.", # Completely irrelevant
        retrieval_context=["France’s capital city is Paris."]
    )
    test_cases.append(test_case_2)

    evaluate(test_cases=test_cases, metrics=[metric])
