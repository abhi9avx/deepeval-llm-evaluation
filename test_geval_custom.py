from config import setup_environment

from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from deepeval.metrics import GEval


from deepeval import evaluate

if __name__ == "__main__":
    setup_environment()
    
    metric = GEval(
        name="Tone Professionalism",
        criteria="Evaluate if the response is professional, polite, and suitable for a business context. Score low for slang, rudeness, or overly casual language.",
        evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
        threshold=0.7,
        async_mode=False
    )
    test_cases = []

    # 1. PASS CASE: Professional
    print("\n--- TEST CASE 1: PROFESSIONAL TONE (SHOULD PASS) ---")
    test_case_1 = LLMTestCase(
        input="Reset password.", 
        actual_output="Please click the 'Forgot Password' link to reset your credentials."
    )
    test_cases.append(test_case_1)

    # 2. FAIL CASE: Unprofessional
    print("\n--- TEST CASE 2: UNPROFESSIONAL TONE (SHOULD FAIL) ---")
    test_case_2 = LLMTestCase(
        input="Reset password.", 
        actual_output="Yo dude, just hit the button lol."
    )
    test_cases.append(test_case_2)

    evaluate(test_cases=test_cases, metrics=[metric])
