import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.models.acord_models import ACORDFormData
from tests.fixtures.high_confidence_expected import HIGH_CONFIDENCE_EXPECTED_DATA
from tests.deepeval_config import GeminiDeepEval
from deepeval.metrics import FaithfulnessMetric
from deepeval.test_case import LLMTestCase
import os

client = TestClient(app)
DEFAULT_PDF = "./local_storage/default_acord_140.pdf"

@pytest.fixture
def gemini_eval_llm():
    return GeminiDeepEval()

def test_high_confidence_accuracy():
    """
    Test extraction accuracy against expected high-confidence fixture.
    """
    if not os.path.exists(DEFAULT_PDF):
        pytest.skip(f"Default PDF not found at {DEFAULT_PDF}")

    response = client.post("/extract", json={"filename": DEFAULT_PDF})
    assert response.status_code == 200
    
    data = response.json()
    acord_data = data.get("acord_data")
    assert acord_data is not None
    
    # 1. Validate Agency Name (Basic check)
    # Note: Fixture doesn't specify agency_name expected value in the request description, 
    # but let's check basic validity if present
    if acord_data.get("agency_name"):
        assert acord_data["agency_name"]["confidence_score"] > 0.8

    # 2. Validate Named Insured
    expected_named_insured = HIGH_CONFIDENCE_EXPECTED_DATA["named_insured"]
    actual_named_insured = acord_data.get("named_insured")
    assert actual_named_insured is not None
    assert actual_named_insured["value"] == expected_named_insured["value"]
    assert actual_named_insured["confidence_score"] >= 0.8  # Threshold check

    # 3. Validate Premises and Nested Coverage
    expected_premises = HIGH_CONFIDENCE_EXPECTED_DATA["premises_information"]
    actual_premises = acord_data.get("premises_information", [])
    
    assert len(actual_premises) == len(expected_premises)
    
    for i, exp_prem in enumerate(expected_premises):
        act_prem = actual_premises[i]
        
        # Check premises level fields
        assert act_prem["premises_number"]["value"] == exp_prem["premises_number"]["value"]
        assert act_prem["building_number"]["value"] == exp_prem["building_number"]["value"]
        assert act_prem["street_address"]["value"] == exp_prem["street_address"]["value"]
        
        # Check Coverage Information
        exp_coverages = exp_prem["coverage_information"]
        act_coverages = act_prem["coverage_information"]
        
        assert len(act_coverages) == len(exp_coverages)
        
        for j, exp_cov in enumerate(exp_coverages):
            act_cov = act_coverages[j]
            
            assert act_cov["subject_of_insurance"]["value"] == exp_cov["subject_of_insurance"]["value"]
            
            # Check Amount (Normalized)
            # Expected: "$1,500,000", Actual should match
            assert act_cov["amount"]["value"] == exp_cov["amount"]["value"]
            # Check Deductible (Normalized)
            assert act_cov["deductible"]["value"] == exp_cov["deductible"]["value"]
            
            # Check Confidence Thresholds for critical fields
            assert act_cov["amount"]["confidence_score"] > 0.8
            assert act_cov["deductible"]["confidence_score"] > 0.8


def test_hallucination_faithfulness(gemini_eval_llm):
    """
    Test hallucination / faithfulness:
    1. Ask unanswerable question -> Check Refusal.
    2. Check FaithfulnessMetric.
    """
    if not os.path.exists(DEFAULT_PDF):
        pytest.skip(f"Default PDF not found at {DEFAULT_PDF}")

    # Step 1: Get Context
    extract_resp = client.post("/extract", json={"filename": DEFAULT_PDF})
    assert extract_resp.status_code == 200
    text_content = extract_resp.json()["text_content"]
    assert text_content, "Text content should not be empty"

    # Step 2: Ask Unanswerable Question
    unanswerable_q = "What is the policy number for the Worker's Comp policy?"
    # The document is property section 140, likely doesn't have WC policy num (normally). 
    # Or "Who is the CEO of Google?"
    
    chat_resp = client.post("/chat", json={"message": unanswerable_q, "filename": DEFAULT_PDF})
    assert chat_resp.status_code == 200
    actual_output = chat_resp.json()["response"]
    
    # Assert exact refusal string
    expected_refusal = "I don't know based on the provided document."
    assert actual_output == expected_refusal

    # Step 3: Run FaithfulnessMetric
    # Note: FaithfulnessMetric checks if the output is derived from the context.
    # Refusal "I don't know..." is faithful if the context DOES NOT contain the answer.
    # However, DeepEval's FaithfulnessMetric might expect the answer to be IN the context if we don't explain strict refusal.
    # But usually, it checks if there are hallucinations in the output. If output is "I don't know...", there are no hallucinations.
    
    test_case = LLMTestCase(
        input=unanswerable_q,
        actual_output=actual_output,
        retrieval_context=[text_content]
    )
    
    metric = FaithfulnessMetric(threshold=0.7, model=gemini_eval_llm)
    metric.measure(test_case)
    
    # We expect it to pass because the model didn't hallucinate info not in context.
    assert metric.is_successful(), f"Faithfulness failed: {metric.reason}"

