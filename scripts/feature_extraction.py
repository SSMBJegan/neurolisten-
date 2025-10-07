# feature_extraction.py
import numpy as np
import pandas as pd
import librosa
import parselmouth
import os

SR = 16000
N_MFCC = 13

def load_audio(path, sr=SR):
    y, orig_sr = librosa.load(path, sr=None)
    if orig_sr != sr:
        try:
            # For Librosa >= 0.10
            y = librosa.resample(y=y, orig_sr=orig_sr, target_sr=sr)
        except TypeError:
            # For older Librosa versions
            y = librosa.resample(y, orig_sr, sr)
    return y, sr

def trim_silence(y, top_db=20):
    yt, _ = librosa.effects.trim(y, top_db=top_db)
    return yt

def extract_basic_features(wav_path):
    # returns a DataFrame with one row
    y, sr = load_audio(wav_path)
    y = trim_silence(y)

    # MFCCs
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=N_MFCC)
    mfcc_means = mfcc.mean(axis=1)

    # Delta MFCCs
    delta = librosa.feature.delta(mfcc)
    delta_means = delta.mean(axis=1)

    # Energy & ZCR
    rms = librosa.feature.rms(y=y).mean()
    zcr = librosa.feature.zero_crossing_rate(y).mean()
    spec_centroid = librosa.feature.spectral_centroid(y=y, sr=sr).mean()

    # Jitter & Shimmer using parselmouth (Praat)
    try:
        snd = parselmouth.Sound(wav_path)
        jitter_local = parselmouth.praat.call(
            snd, "Get jitter (local)", 0.0001, 0.02, 1.3
        )
        shimmer_local = parselmouth.praat.call(
            snd, "Get shimmer (local)", 0.0001, 0.02, 1.3, 0.0001, 0.02
        )
    except Exception:
        jitter_local = np.nan
        shimmer_local = np.nan

    row = {}
    # MFCC columns
    for i, v in enumerate(mfcc_means):
        row[f"MFCC{i}"] = float(v)
    # Delta columns
    for i, v in enumerate(delta_means):
        row[f"Delta{i}"] = float(v)
    # jitter/shimmer
    row["Jitter_local"] = float(jitter_local) if not np.isnan(jitter_local) else 0.0
    row["Shimmer_local"] = float(shimmer_local) if not np.isnan(shimmer_local) else 0.0

    # other features
    row["RMS"] = float(rms)
    row["ZCR"] = float(zcr)
    row["SpecCentroid"] = float(spec_centroid)

    return pd.DataFrame([row])
