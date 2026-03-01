import pandas as pd
from src.handwriting.preprocess import preprocess_image
from src.handwriting.feature_extraction import extract_features
from src.handwriting.scoring import generate_scores

from src.eye_tracking.preprocess import preprocess_dataset
from src.eye_tracking.features import extract_features as extract_eye_features
from src.eye_tracking.scoring import score_features

from src.assessment.assessment_engine import assess_child


def run_full_pipeline(model, image_path, eye_csv_path):
    """
    End-to-end DysDiTect assessment
    """

    # ----------------------------
    # 1️⃣ Handwriting Pipeline
    # ----------------------------
    processed_img = preprocess_image(image_path)
    hand_features = extract_features(processed_img)
    hand_scores = generate_scores(hand_features)

    # ----------------------------
    # 2️⃣ Eye Tracking Pipeline
    # ----------------------------
    eye_df = preprocess_dataset(eye_csv_path)
    eye_features = extract_eye_features(eye_df)
    eye_scores = score_features(eye_features)

    # ----------------------------
    # 3️⃣ Combine Modalities
    # ----------------------------
    fusion_features = {**hand_scores, **eye_scores}

    # Add required metadata
    fusion_features["subject_id"] = "api_input"
    fusion_features["label"] = 0

    sample_series = pd.Series(fusion_features)

    # ----------------------------
    # 4️⃣ Run Assessment
    # ----------------------------
    result = assess_child(model, sample_series)

    return result