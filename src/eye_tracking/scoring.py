import os
import json
import pandas as pd
import numpy as np

# ---------------------------
# Feature Direction Map
# ---------------------------
# +1 → higher value = more dyslexia
# -1 → higher value = less dyslexia
FEATURE_DIRECTIONS = {
    'mean_fixation_duration': +1,
    'std_fixation_duration': +1,
    'fixation_count': +1,
    'total_fixation_time': +1,
    'mean_saccade_length': -1,
    'mean_saccade_duration': +1,
    'backward_saccade_count': +1,
    'backward_saccade_ratio': +1,
    'total_reading_time': +1,
    'fixation_to_saccade_ratio': +1
}

# ---------------------------
# Scoring Functions
# ---------------------------

def compute_feature_scalers(df, feature_cols):
    scalers = {}
    for col in feature_cols:
        scalers[col] = {
            'min': float(df[col].min()),
            'max': float(df[col].max())
        }
    return scalers


def normalize_feature(value, min_val, max_val):
    if max_val == min_val:
        return 0.0
    return (value - min_val) / (max_val - min_val)


def score_features(df, scalers):
    score_df = pd.DataFrame()
    score_df['subject_id'] = df['subject_id']
    score_df['label'] = df['label']

    for feature, direction in FEATURE_DIRECTIONS.items():
        min_val = scalers[feature]['min']
        max_val = scalers[feature]['max']

        normalized = df[feature].apply(
            lambda x: normalize_feature(x, min_val, max_val)
        )

        if direction == -1:
            normalized = 1 - normalized

        score_df[f"{feature}_score"] = normalized.clip(0, 1)

    return score_df
