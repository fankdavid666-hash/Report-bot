import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import re
from io import StringIO

st.set_page_config(
    page_title="Account Transaction Bot",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Account Transaction Bot")
st.markdown("Paste or upload your transaction list. The bot will calculate running balances and show interactive charts.")

# Sidebar
st.sidebar.header("How to use")
st.sidebar.markdown("""
1. Paste a sequence of numbers (with + or -)  
2. Or upload a CSV / TXT file with one number per line  
3. Click **Process Transactions**
""")

# Input methods
input_method = st.radio("Input method", ["Paste text", "Upload file"], horizontal=True)

raw_text = ""
if input_method == "Paste text":
    raw_text = st.text_area(
        "Paste transactions here (example format shown)",
        value="11.18+28+30.06+16.02+15.94+16.13-0.33+25.32+25.07+30.51+97.17-201.34-6+0.03-6+19.89+20.13+92.60-101.01-5.33-2+20-0.38-0.82-51.90-51.49+16.10+69.44+49.55-0.20-51.42-51.71-51.10+19.74-2.78-2.86+9.79-2.87-7.03-3.84-1-10+9.99+22.52-9.08-9.08-0.87-6.45-0.03+33.39+10.30-11.88-11.86-11.86+5-0.09-9.01-10.03+15.76-5+5-6.15-3.84-6.76",
        height=150
    )
else:
    uploaded = st.file_uploader("Upload CSV or TXT (one number per line or comma-separated)", type=["csv", "txt"])
    if uploaded:
        raw_text = uploaded.read().decode("utf-8")

def parse_transactions(text: str) -> list[float]:
    """Extract signed numbers from any text."""
    if not text or not text.strip():
        return []
    # Find all numbers with optional sign
    tokens = re.findall(r"[+-]?\d+\.?\d*", text.replace(",", " "))
    nums = []
    for i, t in enumerate(tokens):
        try:
            nums.append(float(t))
        except ValueError:
            continue
    return nums

if st.button("🚀 Process Transactions", type="primary") or raw_text:
    nums = parse_transactions(raw_text)

    if not nums:
        st.warning("No valid numbers found. Please check your input.")
    else:
        # Calculations
        df = pd.DataFrame({
            "Transaction #": range(1, len(nums) + 1),
            "Amount": nums
        })
        df["Running Balance"] = df["Amount"].cumsum()
        df["Type"] = df["Amount"].apply(lambda x: "Credit" if x >= 0 else "Debit")

        credits = df.loc[df["Amount"] > 0, "Amount"].sum()
        debits = df.loc[df["Amount"] < 0, "Amount"].sum()
        final_balance = df["Running Balance"].iloc[-1]
        max_balance = df["Running Balance"].max()
        min_balance = df["Running Balance"].min()

        # Metrics
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Credits", f"{credits:,.2f}")
        col2.metric("Total Debits", f"{debits:,.2f}")
        col3.metric("Final Balance", f"{final_balance:,.2f}")
        col4.metric("Transactions", len(nums))

        st.divider()

        # Chart
        st.subheader("📈 Running Balance Chart")

        fig = go.Figure()

        # Line
        fig.add_trace(go.Scatter(
            x=df["Transaction #"],
            y=df["Running Balance"],
            mode="lines+markers",
            name="Balance",
            line=dict(color="#1f77b4", width=2),
            marker=dict(size=6),
            hovertemplate="Tx #%{x}<br>Balance: %{y:.2f}<extra></extra>"
        ))

        # Zero line
        fig.add_hline(y=0, line_dash="dash", line_color="gray")

        # Fill
        fig.add_trace(go.Scatter(
            x=df["Transaction #"],
            y=df["Running Balance"],
            fill="tozeroy",
            mode="none",
            fillcolor="rgba(31, 119, 180, 0.2)",
            showlegend=False,
            hoverinfo="skip"
        ))

        fig.update_layout(
            title="Account Running Balance",
            xaxis_title="Transaction Number",
            yaxis_title="Balance",
            hovermode="x unified",
            height=500,
            template="plotly_white"
        )

        st.plotly_chart(fig, use_container_width=True)

        # Extra stats
        st.caption(f"Peak balance: **{max_balance:,.2f}** &nbsp;|&nbsp; Lowest balance: **{min_balance:,.2f}**")

        st.divider()

        # Data table
        st.subheader("📋 Transaction Details")

        # Color the Amount column
        def color_amount(val):
            color = "green" if val >= 0 else "red"
            return f"color: {color}"

        styled = df.style.format({
            "Amount": "{:+.2f}",
            "Running Balance": "{:.2f}"
        }).applymap(color_amount, subset=["Amount"])

        st.dataframe(styled, use_container_width=True, height=400)

        # Download
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Download results as CSV",
            data=csv,
            file_name="transaction_report.csv",
            mime="text/csv"
        )

st.markdown("---")
st.markdown("Built with ❤️ using Streamlit • Paste any list of signed numbers and get instant analysis.")
