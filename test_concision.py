from config import setup_environment

from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from deepeval.metrics import GEval


from deepeval import evaluate

if __name__ == "__main__":
    setup_environment()
    
    metric = GEval(
        name="Concision",
        criteria="Determine if the 'actual output' is concise and direct. Score low if the output contains unnecessary filler words, repetitive information, or long-winded introductory and concluding phrases that don't add value to the answer.",
        evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
        threshold=0.7,
        async_mode=False
    )
    test_cases = []

    # 1. PASS CASE: Concise Answer
    print("\n--- TEST CASE 1: CONCISE ANSWER (SHOULD PASS) ---")
    test_case_1 = LLMTestCase(
        input="What is the capital of France?", 
        actual_output="Paris"
    )
    test_cases.append(test_case_1)

    # 2. FAIL CASE: Wordy Answer
    print("\n--- TEST CASE 2: WORDY ANSWER (SHOULD FAIL) ---")
    test_case_2 = LLMTestCase(
        input="What is the capital of France?", 
        actual_output="Thank you for your question. To answer your query about the capital of France, "
                      "it is important to note that France is a significant country in Europe. "
                      "The capital city of the nation of France is Paris. I hope this information correctly "
                      "answers your question today."
    )
    test_cases.append(test_case_2)

    evaluate(test_cases=test_cases, metrics=[metric])
