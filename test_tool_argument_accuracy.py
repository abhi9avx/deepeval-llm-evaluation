from config import setup_environment

from deepeval.test_case import LLMTestCase, ToolCall
from deepeval.metrics import ArgumentCorrectnessMetric


from deepeval import evaluate

if __name__ == "__main__":
    setup_environment()
    
    metric = ArgumentCorrectnessMetric(threshold=0.7, async_mode=False)
    test_cases = []

    # 1. PASS CASE: Correct Arguments
    print("\n--- TEST CASE 1: CORRECT ARGUMENTS (SHOULD PASS) ---")
    correct_call = ToolCall(name="book_flight", input_parameters={"destination": "Paris", "date": "2024-10-01"})
    test_case_1 = LLMTestCase(
        input="Book a flight to Paris for October 1st.",
        actual_output="I have processed your request.",
        tools_called=[correct_call]
    )
    test_cases.append(test_case_1)

    # 2. FAIL CASE: Incorrect Arguments
    print("\n--- TEST CASE 2: INCORRECT ARGUMENTS (SHOULD FAIL) ---")
    incorrect_call = ToolCall(name="book_flight", input_parameters={"destination": "London", "date": "2024-10-01"})
    test_case_2 = LLMTestCase(
        input="Book a flight to Paris for October 1st.",
        actual_output="I have processed your request.",
        tools_called=[incorrect_call]
    )
    test_cases.append(test_case_2)

    # Run execution using evaluate() which logs to Confident AI
    evaluate(test_cases=test_cases, metrics=[metric])
