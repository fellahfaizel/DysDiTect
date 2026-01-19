import os
import pandas as pd
import numpy as np

# ---------------------------
# Feature Extraction
# ---------------------------

def extract_features(fixations_df, saccades_df):
    features = {}

    # ---- Fixation-based features ----
    if not fixations_df.empty:
        features['mean_fixation_duration'] = fixations_df['duration'].mean()
        features['std_fixation_duration'] = fixations_df['duration'].std()
        features['fixation_count'] = len(fixations_df)
        features['total_fixation_time'] = fixations_df['duration'].sum()
    else:
        features.update({
            'mean_fixation_duration': 0,
            'std_fixation_duration': 0,
            'fixation_count': 0,
            'total_fixation_time': 0
        })

    # ---- Saccade-based features ----
    if not saccades_df.empty:
        features['mean_saccade_length'] = saccades_df['length'].mean()
        features['mean_saccade_duration'] = saccades_df['duration'].mean()

        backward = saccades_df[saccades_df['direction'] == 'backward']
        features['backward_saccade_count'] = len(backward)
        features['backward_saccade_ratio'] = (
            len(backward) / len(saccades_df)
        )
    else:
        features.update({
            'mean_saccade_length': 0,
            'mean_saccade_duration': 0,
            'backward_saccade_count': 0,
            'backward_saccade_ratio': 0
        })

    # ---- Combined features ----
    total_reading_time = (
        features['total_fixation_time'] +
        saccades_df['duration'].sum() if not saccades_df.empty else 0
    )

    features['total_reading_time'] = total_reading_time

    if len(saccades_df) > 0:
        features['fixation_to_saccade_ratio'] = (
            features['fixation_count'] / len(saccades_df)
        )
    else:
        features['fixation_to_saccade_ratio'] = 0

    return features
