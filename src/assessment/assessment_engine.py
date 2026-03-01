import pandas as pd
from .risk_interpreter import predict_risk
from .behaviour_interpreter import generate_behavioural_findings


def assess_child(model, sample_row: pd.Series):
    """
    Full assessment pipeline
    """

    # prepare features for model
    features = sample_row.drop(labels=["subject_id", "label"]).to_frame().T

    # Step-1: risk prediction
    probability, risk = predict_risk(model, features)

    # Step-2: behaviour explanation
    findings = generate_behavioural_findings(sample_row.to_dict())

    return {
        "probability": float(probability),
        "risk_level": risk,
        "findings": findings
    }
