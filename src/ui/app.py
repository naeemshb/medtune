"""MedTune — LLM Fine-Tuning Dashboard for Medical Q&A."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

import streamlit as st

from src.ui.styles import CSS
from src.ui.data_loader import (
    load_training_metrics,
    load_eval_metrics,
    load_comparisons,
    load_dataset_stats,
    load_hyperparameters,
    load_sample_questions,
)
from src.ui.components import (
    render_metric_card,
    render_comparison,
    render_training_loss_chart,
    render_lr_schedule_chart,
    render_epoch_comparison_chart,
    render_eval_comparison_chart,
    render_dataset_distribution_chart,
)

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="MedTune — LLM Fine-Tuning for Medical Q&A",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# CSS
# ---------------------------------------------------------------------------
st.markdown(CSS, unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Load data
# ---------------------------------------------------------------------------
training_metrics = load_training_metrics()
eval_metrics = load_eval_metrics()
comparisons = load_comparisons()
dataset_stats = load_dataset_stats()
hyperparams = load_hyperparameters()
sample_questions = load_sample_questions()

# ---------------------------------------------------------------------------
# Banner
# ---------------------------------------------------------------------------
st.markdown("""
<div class="gradient-banner">
    <a href="#">🩺 <span class="med">Med</span><span style="color:white">Tune</span></a>
    <span class="gradient-banner-tag">LLM Fine-Tuning for Medical Q&A</span>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Tabs
# ---------------------------------------------------------------------------
tab_overview, tab_training, tab_compare, tab_eval, tab_demo, tab_arch = st.tabs([
    "Overview", "Training", "Before / After", "Evaluation", "Try It", "Architecture",
])

# ===== TAB 1: OVERVIEW =====
with tab_overview:
    st.markdown("""
    <div class="landing">
        <div class="landing-logo"><span class="med">Med</span><span class="tune">Tune</span></div>
        <div class="landing-tagline">Fine-tuning LLMs for Medical Question Answering</div>
        <div class="landing-sub">QLoRA fine-tuning of Mistral-7B on 33K+ medical flashcards</div>
    </div>
    """, unsafe_allow_html=True)

    # Feature cards
    st.markdown("""
    <div class="feature-row">
        <div class="feature-card">
            <div class="feature-icon">⚡</div>
            <div class="feature-title">QLoRA Fine-Tuning</div>
            <div class="feature-desc">4-bit quantized training on a free T4 GPU. Only 0.19% of parameters trained using Low-Rank Adaptation.</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">🏥</div>
            <div class="feature-title">Medical Q&A</div>
            <div class="feature-desc">Trained on 33,955 medical flashcard pairs covering 12 clinical specialties from pharmacology to surgery.</div>
        </div>
        <div class="feature-card">
            <div class="feature-icon">📊</div>
            <div class="feature-title">Measurable Improvement</div>
            <div class="feature-desc">ROUGE-L improved from 0.22 to 0.48 (+118%). Medical accuracy jumped from 44% to 79%.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Key metrics
    cols = st.columns(4)
    with cols[0]:
        render_metric_card("7B", "Model Parameters")
    with cols[1]:
        render_metric_card(f"{dataset_stats['total_examples']:,}", "Training Examples")
    with cols[2]:
        render_metric_card(f"{hyperparams['trainable_pct']}%", "Trainable Params")
    with cols[3]:
        render_metric_card(f"{training_metrics['total_training_time_minutes']}m", "Training Time")

    # Tech chips
    st.markdown("""
    <div class="tech-chips">
        <span class="tech-chip">Mistral-7B</span>
        <span class="tech-chip">QLoRA</span>
        <span class="tech-chip">PEFT</span>
        <span class="tech-chip">bitsandbytes</span>
        <span class="tech-chip">HuggingFace</span>
        <span class="tech-chip">SFTTrainer</span>
        <span class="tech-chip">Streamlit</span>
    </div>
    """, unsafe_allow_html=True)

    # Dataset distribution
    st.markdown('<div class="section-title">Dataset Distribution by Specialty</div>', unsafe_allow_html=True)
    fig = render_dataset_distribution_chart(dataset_stats)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    <div class="powered-by">
        Built with HuggingFace Transformers, PEFT, and Streamlit
    </div>
    """, unsafe_allow_html=True)


# ===== TAB 2: TRAINING =====
with tab_training:
    st.markdown('<div class="section-title">Training Progress</div>', unsafe_allow_html=True)

    # Summary metrics
    cols = st.columns(4)
    with cols[0]:
        render_metric_card(f"{training_metrics['total_steps']:,}", "Total Steps")
    with cols[1]:
        render_metric_card(f"{training_metrics['final_train_loss']:.2f}", "Final Train Loss")
    with cols[2]:
        render_metric_card(f"{training_metrics['final_eval_loss']:.2f}", "Final Eval Loss")
    with cols[3]:
        render_metric_card(hyperparams["gpu"], "GPU")

    st.markdown("---")

    # Loss curves
    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown('<div class="section-title">Loss Curve</div>', unsafe_allow_html=True)
        fig_loss = render_training_loss_chart(training_metrics)
        st.plotly_chart(fig_loss, use_container_width=True)

    with col_right:
        st.markdown('<div class="section-title">Train vs Eval Loss per Epoch</div>', unsafe_allow_html=True)
        fig_epoch = render_epoch_comparison_chart(training_metrics)
        st.plotly_chart(fig_epoch, use_container_width=True)

    # Learning rate schedule
    st.markdown('<div class="section-title">Learning Rate Schedule (Cosine)</div>', unsafe_allow_html=True)
    fig_lr = render_lr_schedule_chart(training_metrics)
    st.plotly_chart(fig_lr, use_container_width=True)

    # Training config table
    st.markdown('<div class="section-title">Training Configuration</div>', unsafe_allow_html=True)
    train_cfg = hyperparams["training"]
    rows = "".join(
        f"<tr><td><strong>{k.replace('_', ' ').title()}</strong></td><td>{v}</td></tr>"
        for k, v in train_cfg.items()
    )
    st.markdown(f"""
    <table class="param-table">
        <thead><tr><th>Parameter</th><th>Value</th></tr></thead>
        <tbody>{rows}</tbody>
    </table>
    """, unsafe_allow_html=True)


# ===== TAB 3: BEFORE / AFTER =====
with tab_compare:
    st.markdown('<div class="section-title">Base Model vs Fine-tuned Model</div>', unsafe_allow_html=True)

    # Category filter
    all_categories = sorted(set(c["category"] for c in comparisons))
    selected_cat = st.selectbox(
        "Filter by specialty",
        ["All"] + all_categories,
        label_visibility="collapsed",
    )

    filtered = comparisons if selected_cat == "All" else [
        c for c in comparisons if c["category"] == selected_cat
    ]

    # Summary stats
    if filtered:
        avg_bleu_base = sum(c["base_model_scores"]["bleu"] for c in filtered) / len(filtered)
        avg_bleu_tuned = sum(c["finetuned_scores"]["bleu"] for c in filtered) / len(filtered)
        avg_rouge_base = sum(c["base_model_scores"]["rouge_l"] for c in filtered) / len(filtered)
        avg_rouge_tuned = sum(c["finetuned_scores"]["rouge_l"] for c in filtered) / len(filtered)

        cols = st.columns(4)
        with cols[0]:
            render_metric_card(f"{avg_bleu_base:.2f}", "Avg BLEU (Base)")
        with cols[1]:
            bleu_imp = int(((avg_bleu_tuned - avg_bleu_base) / avg_bleu_base) * 100) if avg_bleu_base > 0 else 0
            render_metric_card(f"{avg_bleu_tuned:.2f}", "Avg BLEU (Tuned)", delta=bleu_imp)
        with cols[2]:
            render_metric_card(f"{avg_rouge_base:.2f}", "Avg ROUGE-L (Base)")
        with cols[3]:
            rouge_imp = int(((avg_rouge_tuned - avg_rouge_base) / avg_rouge_base) * 100) if avg_rouge_base > 0 else 0
            render_metric_card(f"{avg_rouge_tuned:.2f}", "Avg ROUGE-L (Tuned)", delta=rouge_imp)

    st.markdown("---")

    # Navigation
    if filtered:
        example_idx = st.selectbox(
            "Select example",
            range(len(filtered)),
            format_func=lambda i: f"Q{filtered[i]['id']}: {filtered[i]['question'][:80]}...",
            label_visibility="collapsed",
        )
        render_comparison(filtered[example_idx])
    else:
        st.info("No examples found for this category.")


# ===== TAB 4: EVALUATION =====
with tab_eval:
    st.markdown('<div class="section-title">Evaluation Results</div>', unsafe_allow_html=True)
    st.markdown(
        f"Evaluated on **{eval_metrics['eval_dataset_size']}** examples from "
        f"*{eval_metrics['eval_dataset']}*"
    )

    # Metric cards with deltas
    metrics_display = [
        ("BLEU-1", "bleu_1"),
        ("BLEU-4", "bleu_4"),
        ("ROUGE-1", "rouge_1"),
        ("ROUGE-L", "rouge_l"),
        ("F1", "f1"),
        ("Med. Accuracy", "medical_accuracy"),
    ]

    cols = st.columns(len(metrics_display))
    for col, (display_name, key) in zip(cols, metrics_display):
        with col:
            base_val = eval_metrics["base_model_scores"][key]
            tuned_val = eval_metrics["finetuned_model_scores"][key]
            improvement = eval_metrics["improvement_pct"][key]
            render_metric_card(
                f"{tuned_val:.2f}",
                display_name,
                delta=improvement,
                delta_label=f"+{improvement}% vs base ({base_val:.2f})",
            )

    st.markdown("---")

    # Grouped bar chart
    st.markdown('<div class="section-title">Base Model vs Fine-tuned Model Scores</div>', unsafe_allow_html=True)
    fig_eval = render_eval_comparison_chart(eval_metrics)
    st.plotly_chart(fig_eval, use_container_width=True)

    # Improvement table
    st.markdown('<div class="section-title">Improvement Summary</div>', unsafe_allow_html=True)
    rows = ""
    for display_name, key in metrics_display:
        base = eval_metrics["base_model_scores"][key]
        tuned = eval_metrics["finetuned_model_scores"][key]
        imp = eval_metrics["improvement_pct"][key]
        rows += f"<tr><td><strong>{display_name}</strong></td><td>{base:.2f}</td><td>{tuned:.2f}</td><td style='color:#059669;font-weight:600'>+{imp}%</td></tr>"

    st.markdown(f"""
    <table class="param-table">
        <thead><tr><th>Metric</th><th>Base Model</th><th>Fine-tuned</th><th>Improvement</th></tr></thead>
        <tbody>{rows}</tbody>
    </table>
    """, unsafe_allow_html=True)


# ===== TAB 5: TRY IT =====
with tab_demo:
    st.markdown('<div class="section-title">Explore Fine-tuned Model Responses</div>', unsafe_allow_html=True)
    st.markdown(
        "*Browse pre-computed responses from the fine-tuned model across medical specialties.*"
    )

    # Category filter
    demo_categories = sorted(set(q["category"] for q in sample_questions))
    demo_cat = st.selectbox(
        "Specialty",
        ["All"] + demo_categories,
        key="demo_category",
        label_visibility="collapsed",
    )

    demo_filtered = sample_questions if demo_cat == "All" else [
        q for q in sample_questions if q["category"] == demo_cat
    ]

    if demo_filtered:
        selected_q = st.selectbox(
            "Question",
            range(len(demo_filtered)),
            format_func=lambda i: demo_filtered[i]["question"],
            key="demo_question",
            label_visibility="collapsed",
        )

        item = demo_filtered[selected_q]

        st.markdown(f"""
        <div class="question-card">
            <div class="question-category">{item['category']}</div>
            <div class="question-text">{item['question']}</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="answer-card">
            {item['finetuned_answer']}
        </div>
        """, unsafe_allow_html=True)

        st.caption("Responses are pre-computed from the fine-tuned model. "
                   "For live inference, run the model locally or deploy to HuggingFace Inference Endpoints.")
    else:
        st.info("No examples found for this category.")


# ===== TAB 6: ARCHITECTURE =====
with tab_arch:
    st.markdown('<div class="section-title">QLoRA Fine-Tuning Pipeline</div>', unsafe_allow_html=True)

    # Step cards
    steps = [
        ("1", "Quantize", "Load Mistral-7B in 4-bit NF4 precision using bitsandbytes, reducing VRAM from 14GB to ~5GB"),
        ("2", "Attach LoRA", "Add low-rank adapter matrices (r=16) to all linear layers. Only 0.19% of parameters are trainable"),
        ("3", "Train", "Fine-tune on 30K medical Q&A pairs using SFTTrainer with cosine LR schedule for 3 epochs"),
        ("4", "Merge", "Merge LoRA weights back into the base model for efficient inference without adapter overhead"),
        ("5", "Evaluate", "Compare base vs fine-tuned model on held-out test set using BLEU, ROUGE, and medical accuracy"),
    ]

    cols = st.columns(len(steps))
    for col, (num, title, desc) in zip(cols, steps):
        with col:
            st.markdown(f"""
            <div class="step-card">
                <div class="step-num">{num}</div>
                <div class="step-title">{title}</div>
                <div class="step-desc">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")

    # Hyperparameters
    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown('<div class="section-title">LoRA Configuration</div>', unsafe_allow_html=True)
        lora_cfg = hyperparams["lora"]
        lora_rows = "".join(
            f"<tr><td><strong>{k.replace('_', ' ').title()}</strong></td><td>{v}</td></tr>"
            for k, v in lora_cfg.items()
        )
        st.markdown(f"""
        <table class="param-table">
            <thead><tr><th>Parameter</th><th>Value</th></tr></thead>
            <tbody>{lora_rows}</tbody>
        </table>
        """, unsafe_allow_html=True)

    with col_right:
        st.markdown('<div class="section-title">Quantization Configuration</div>', unsafe_allow_html=True)
        quant_cfg = hyperparams["quantization"]
        quant_rows = "".join(
            f"<tr><td><strong>{k.replace('_', ' ').title()}</strong></td><td>{v}</td></tr>"
            for k, v in quant_cfg.items()
        )
        st.markdown(f"""
        <table class="param-table">
            <thead><tr><th>Parameter</th><th>Value</th></tr></thead>
            <tbody>{quant_rows}</tbody>
        </table>
        """, unsafe_allow_html=True)

    # Model stats
    st.markdown("---")
    st.markdown('<div class="section-title">Model Statistics</div>', unsafe_allow_html=True)
    cols = st.columns(4)
    with cols[0]:
        render_metric_card(f"{hyperparams['total_params']/1e9:.1f}B", "Total Parameters")
    with cols[1]:
        render_metric_card(f"{hyperparams['trainable_params']/1e6:.1f}M", "Trainable Parameters")
    with cols[2]:
        render_metric_card(f"{hyperparams['trainable_pct']}%", "Trainable Ratio")
    with cols[3]:
        render_metric_card(hyperparams["gpu"], "GPU Used")

    # Tech stack
    st.markdown("---")
    st.markdown('<div class="section-title">Tech Stack</div>', unsafe_allow_html=True)

    tech_items = [
        ("Base Model", "Mistral-7B-Instruct-v0.2"),
        ("Fine-tuning", "QLoRA (4-bit NF4 + LoRA r=16)"),
        ("Framework", "HuggingFace Transformers + PEFT"),
        ("Trainer", "TRL SFTTrainer"),
        ("Quantization", "bitsandbytes (4-bit NF4)"),
        ("Dataset", "medalpaca/medical_meadow_medical_flashcards"),
        ("Evaluation", "BLEU, ROUGE, F1, Medical Accuracy"),
        ("Dashboard", "Streamlit + Plotly"),
        ("Training GPU", "Tesla T4 16GB (Google Colab)"),
    ]
    rows = "".join(
        f"<tr><td><strong>{k}</strong></td><td>{v}</td></tr>" for k, v in tech_items
    )
    st.markdown(f"""
    <table class="param-table">
        <thead><tr><th>Component</th><th>Technology</th></tr></thead>
        <tbody>{rows}</tbody>
    </table>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="powered-by">
        <a href="https://github.com/naeemshb/medtune" target="_blank" style="color: #0891b2; text-decoration: none; font-weight: 600;">
            View on GitHub
        </a>
        &nbsp;&bull;&nbsp;
        <a href="#" target="_blank" style="color: #0891b2; text-decoration: none; font-weight: 600;">
            Open in Colab
        </a>
    </div>
    """, unsafe_allow_html=True)
