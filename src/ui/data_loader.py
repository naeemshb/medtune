"""Load pre-computed JSON data files with caching."""

import json
import streamlit as st
from src.config import DATA_DIR


@st.cache_data
def load_training_metrics():
    return json.loads((DATA_DIR / "training_metrics.json").read_text())


@st.cache_data
def load_eval_metrics():
    return json.loads((DATA_DIR / "eval_metrics.json").read_text())


@st.cache_data
def load_comparisons():
    return json.loads((DATA_DIR / "comparisons.json").read_text())


@st.cache_data
def load_dataset_stats():
    return json.loads((DATA_DIR / "dataset_stats.json").read_text())


@st.cache_data
def load_hyperparameters():
    return json.loads((DATA_DIR / "hyperparameters.json").read_text())


@st.cache_data
def load_sample_questions():
    return json.loads((DATA_DIR / "sample_questions.json").read_text())
