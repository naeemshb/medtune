"""Reusable UI components for MedTune dashboard."""

import streamlit as st
import plotly.graph_objects as go


def render_metric_card(value, label, delta=None, delta_label=None):
    """Render a single metric card with optional delta indicator."""
    delta_html = ""
    if delta is not None:
        cls = "positive" if delta > 0 else "negative"
        sign = "+" if delta > 0 else ""
        text = f"{sign}{delta}%" if delta_label is None else delta_label
        delta_html = f'<div class="metric-delta {cls}">{text}</div>'

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-val">{value}</div>
        <div class="metric-label">{label}</div>
        {delta_html}
    </div>
    """, unsafe_allow_html=True)


def render_comparison(item):
    """Render a before/after comparison for a single question."""
    st.markdown(f"""
    <div class="question-card">
        <div class="question-category">{item['category']}</div>
        <div class="question-text">{item['question']}</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        base_scores = item.get("base_model_scores", {})
        bleu_b = base_scores.get("bleu", 0)
        rouge_b = base_scores.get("rouge_l", 0)
        st.markdown(f"""
        <div class="comparison-card base">
            <div class="comparison-label base">Base Model (Mistral-7B)</div>
            <div class="comparison-text">{item['base_model_answer']}</div>
            <div style="margin-top: 12px;">
                <span class="score-badge base">BLEU {bleu_b:.2f}</span>
                <span class="score-badge base">ROUGE-L {rouge_b:.2f}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        tuned_scores = item.get("finetuned_scores", {})
        bleu_t = tuned_scores.get("bleu", 0)
        rouge_t = tuned_scores.get("rouge_l", 0)
        st.markdown(f"""
        <div class="comparison-card tuned">
            <div class="comparison-label tuned">Fine-tuned (MedTune)</div>
            <div class="comparison-text">{item['finetuned_answer']}</div>
            <div style="margin-top: 12px;">
                <span class="score-badge tuned">BLEU {bleu_t:.2f}</span>
                <span class="score-badge tuned">ROUGE-L {rouge_t:.2f}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    if "reference_answer" in item:
        with st.expander("Reference Answer"):
            st.markdown(f"""
            <div class="comparison-card reference">
                <div class="comparison-label reference">Ground Truth</div>
                <div class="comparison-text">{item['reference_answer']}</div>
            </div>
            """, unsafe_allow_html=True)


def render_training_loss_chart(metrics):
    """Render training loss curve with plotly."""
    steps_data = metrics["steps"]
    steps = [s["step"] for s in steps_data]
    losses = [s["train_loss"] for s in steps_data]

    eval_steps = [s["step"] for s in steps_data if s.get("eval_loss") is not None]
    eval_losses = [s["eval_loss"] for s in steps_data if s.get("eval_loss") is not None]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=steps, y=losses,
        mode="lines",
        name="Training Loss",
        line=dict(color="#0891b2", width=2.5),
    ))
    fig.add_trace(go.Scatter(
        x=eval_steps, y=eval_losses,
        mode="markers+lines",
        name="Eval Loss",
        line=dict(color="#f59e0b", width=2, dash="dot"),
        marker=dict(size=8, color="#f59e0b"),
    ))
    fig.update_layout(
        xaxis_title="Step",
        yaxis_title="Loss",
        template="plotly_white",
        height=380,
        margin=dict(l=40, r=20, t=30, b=40),
        legend=dict(x=0.7, y=0.95),
        font=dict(family="Inter, sans-serif"),
    )
    return fig


def render_lr_schedule_chart(metrics):
    """Render learning rate schedule chart."""
    steps_data = metrics["steps"]
    steps = [s["step"] for s in steps_data]
    lrs = [s["learning_rate"] for s in steps_data]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=steps, y=lrs,
        mode="lines",
        name="Learning Rate",
        line=dict(color="#0d9488", width=2.5),
        fill="tozeroy",
        fillcolor="rgba(13, 148, 136, 0.1)",
    ))
    fig.update_layout(
        xaxis_title="Step",
        yaxis_title="Learning Rate",
        template="plotly_white",
        height=300,
        margin=dict(l=40, r=20, t=30, b=40),
        font=dict(family="Inter, sans-serif"),
    )
    return fig


def render_epoch_comparison_chart(metrics):
    """Render train vs eval loss per epoch as grouped bar chart."""
    epochs = [e["epoch"] for e in metrics["epoch_metrics"]]
    train_losses = [e["train_loss"] for e in metrics["epoch_metrics"]]
    eval_losses = [e["eval_loss"] for e in metrics["epoch_metrics"]]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=[f"Epoch {e}" for e in epochs],
        y=train_losses,
        name="Train Loss",
        marker_color="#0891b2",
    ))
    fig.add_trace(go.Bar(
        x=[f"Epoch {e}" for e in epochs],
        y=eval_losses,
        name="Eval Loss",
        marker_color="#f59e0b",
    ))
    fig.update_layout(
        barmode="group",
        yaxis_title="Loss",
        template="plotly_white",
        height=380,
        margin=dict(l=40, r=20, t=30, b=40),
        legend=dict(x=0.7, y=0.95),
        font=dict(family="Inter, sans-serif"),
    )
    return fig


def render_eval_comparison_chart(eval_data):
    """Render base vs fine-tuned metrics as grouped bar chart."""
    metrics_names = list(eval_data["base_model_scores"].keys())
    display_names = [n.upper().replace("_", " ") for n in metrics_names]
    base_vals = [eval_data["base_model_scores"][m] for m in metrics_names]
    tuned_vals = [eval_data["finetuned_model_scores"][m] for m in metrics_names]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=display_names,
        y=base_vals,
        name="Base Model",
        marker_color="#94a3b8",
    ))
    fig.add_trace(go.Bar(
        x=display_names,
        y=tuned_vals,
        name="Fine-tuned",
        marker_color="#0891b2",
    ))
    fig.update_layout(
        barmode="group",
        yaxis_title="Score",
        template="plotly_white",
        height=400,
        margin=dict(l=40, r=20, t=30, b=40),
        legend=dict(x=0.75, y=0.95),
        font=dict(family="Inter, sans-serif"),
    )
    return fig


def render_dataset_distribution_chart(stats):
    """Render dataset category distribution as horizontal bar chart."""
    categories = stats["categories"]
    names = list(categories.keys())
    counts = list(categories.values())

    # Sort by count descending
    paired = sorted(zip(counts, names), reverse=True)
    counts, names = zip(*paired)

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=list(counts),
        y=list(names),
        orientation="h",
        marker_color="#0891b2",
        marker_line=dict(color="#067a96", width=1),
    ))
    fig.update_layout(
        xaxis_title="Number of Examples",
        template="plotly_white",
        height=400,
        margin=dict(l=120, r=20, t=20, b=40),
        yaxis=dict(autorange="reversed"),
        font=dict(family="Inter, sans-serif"),
    )
    return fig
