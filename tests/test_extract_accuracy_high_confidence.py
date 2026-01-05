HIGH_CONFIDENCE_EXPECTED_DATA = {
    "named_insured": {
        "value": "TechInnovate Solutions Inc.",
        "confidence_score": 0.95,
        "reasoning": "Found in NAMED INSURED field in header section"
    },
    "premises_information": [
        {
            "premises_number": {
                "value": "001",
                "confidence_score": 0.98,
                "reasoning": "Found in Premises # field under PREMISES INFORMATION"
            },
            "street_address": {
                "value": "123 Future Lane, Austin, TX 78701",
                "confidence_score": 0.95,
                "reasoning": "Found in Address line under PREMISES INFORMATION"
            },
            "building_number": {
                "value": "001",
                "confidence_score": 0.95,
                "reasoning": "Found in Building # field under PREMISES INFORMATION"
            },
            "coverage_information": [
                {
                    "subject_of_insurance": {
                        "value": "Building",
                        "confidence_score": 0.97,
                        "reasoning": "Found in coverage row under Subject of Insurance column"
                    },
                    "amount": {
                        "value": "$1,500,000",
                        "confidence_score": 0.98,
                        "reasoning": "Found in Amount column for Building coverage"
                    },
                    "coinsurance_pct": {
                        "value": "80%",
                        "confidence_score": 0.95,
                        "reasoning": "Found in Coins % column for Building coverage"
                    },
                    "valuation": {
                        "value": "RC",
                        "confidence_score": 0.94,
                        "reasoning": "Found in Valuation column for Building coverage"
                    },
                    "causes_of_loss": {
                        "value": "Special",
                        "confidence_score": 0.94,
                        "reasoning": "Found in Causes of Loss column for Building coverage"
                    },
                    "deductible": {
                        "value": "$5,000",
                        "confidence_score": 0.96,
                        "reasoning": "Found in Deductible column for Building coverage"
                    }
                },
                {
                    "subject_of_insurance": {
                        "value": "Business Personal Property",
                        "confidence_score": 0.96,
                        "reasoning": "Found in coverage row under Subject of Insurance column"
                    },
                    "amount": {
                        "value": "$500,000",
                        "confidence_score": 0.97,
                        "reasoning": "Found in Amount column for BPP coverage"
                    },
                    "coinsurance_pct": {
                        "value": "90%",
                        "confidence_score": 0.94,
                        "reasoning": "Found in Coins % column for BPP coverage"
                    },
                    "valuation": {
                        "value": "ACV",
                        "confidence_score": 0.93,
                        "reasoning": "Found in Valuation column for BPP coverage"
                    },
                    "causes_of_loss": {
                        "value": "Broad",
                        "confidence_score": 0.93,
                        "reasoning": "Found in Causes of Loss column for BPP coverage"
                    },
                    "deductible": {
                        "value": "$1,000",
                        "confidence_score": 0.95,
                        "reasoning": "Found in Deductible column for BPP coverage"
                    }
                }
            ]
        }
    ]
}
