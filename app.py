import streamlit as st
import tempfile
import os
import pandas as pd
import plotly.express as px
from io import BytesIO
from utils.pdf_reader import extract_text
from utils.normalizer import clean_text
from detector import detect_issuer
from main import PARSER_MAP

st.set_page_config(
    page_title="Credit Card Insights",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium UI
st.markdown("""
<style>
    .metric-card {
        background-color: #1E1E1E;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #333;
        text-align: center;
    }
    .metric-label {
        color: #888;
        font-size: 14px;
        margin-bottom: 5px;
    }
    .metric-value {
        color: #FFF;
        font-size: 24px;
        font-weight: bold;
    }
    .stApp {
        background-color: #0E1117;
    }
</style>
""", unsafe_allow_html=True)

st.title("💳 Credit Card Insights")
st.markdown("### Transform your statements into actionable financial intelligence.")

with st.sidebar:
    st.header("📂 Data Source")
    uploaded_files = st.file_uploader("Upload Statements (PDF)", type="pdf", accept_multiple_files=True)
    st.info("Supported Banks: Amex, Chase, HDFC, ICICI, Wells Fargo")

if uploaded_files:
    results = []
    
    with st.status("Processing statements...", expanded=True) as status:
        progress_bar = st.progress(0)
        
        for i, uploaded_file in enumerate(uploaded_files):
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
                tmp_file.write(uploaded_file.read())
                tmp_path = tmp_file.name

            try:
                # 1. Extract Text
                raw_text = extract_text(tmp_path)
                
                # 2. Clean Text
                cleaned_text = clean_text(raw_text)
                
                # 3. Detect Issuer
                issuer = detect_issuer(cleaned_text)
                
                # 4. Parse
                if issuer in PARSER_MAP:
                    parser_class = PARSER_MAP[issuer]
                    parser = parser_class(cleaned_text)
                    data = parser.parse()
                    data["filename"] = uploaded_file.name
                    results.append(data)
                else:
                    st.warning(f"⚠️ {uploaded_file.name}: Unsupported issuer '{issuer}'")
                    
            except Exception as e:
                st.error(f"❌ {uploaded_file.name}: {e}")
                
            finally:
                if os.path.exists(tmp_path):
                    os.remove(tmp_path)
            
            progress_bar.progress((i + 1) / len(uploaded_files))
        
        status.update(label="Processing complete!", state="complete", expanded=False)

    if results:
        df = pd.DataFrame(results)
        
        # Clean amount string to float for stats
        def clean_amount(val):
            if isinstance(val, str):
                return float(val.replace(",", "").replace("₹", "").replace("$", ""))
            return 0.0
            
        df["total_due_float"] = df["total_amount_due"].apply(clean_amount)
        df["min_due_float"] = df["minimum_amount_due"].apply(clean_amount)
        
        # --- Top Metrics ---
        st.divider()
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""<div class="metric-card">
                <div class="metric-label">Total Outstanding</div>
                <div class="metric-value">{df['total_due_float'].sum():,.2f}</div>
            </div>""", unsafe_allow_html=True)
            
        with col2:
            st.markdown(f"""<div class="metric-card">
                <div class="metric-label">Total Minimum Due</div>
                <div class="metric-value">{df['min_due_float'].sum():,.2f}</div>
            </div>""", unsafe_allow_html=True)

        with col3:
            st.markdown(f"""<div class="metric-card">
                <div class="metric-label">Avg. Statement Value</div>
                <div class="metric-value">{df['total_due_float'].mean():,.2f}</div>
            </div>""", unsafe_allow_html=True)
            
        with col4:
            st.markdown(f"""<div class="metric-card">
                <div class="metric-label">Statements Processed</div>
                <div class="metric-value">{len(df)}</div>
            </div>""", unsafe_allow_html=True)

        st.divider()
        
        # --- Visualizations ---
        col_chart_1, col_chart_2 = st.columns(2)
        
        with col_chart_1:
            st.subheader("🏦 Distribution by Bank")
            fig_pie = px.pie(df, values='total_due_float', names='issuer', hole=0.4, color_discrete_sequence=px.colors.qualitative.Pastel)
            fig_pie.update_layout(showlegend=True)
            st.plotly_chart(fig_pie, use_container_width=True)
            
        with col_chart_2:
            st.subheader("📊 Minimum vs Total Due")
            fig_bar = px.bar(df, x='issuer', y=['min_due_float', 'total_due_float'], barmode='group',
                             labels={'value': 'Amount', 'issuer': 'Bank', 'variable': 'Type'},
                             color_discrete_sequence=['#FF7F50', '#6495ED'])
            st.plotly_chart(fig_bar, use_container_width=True)

        # --- Data Table ---
        st.subheader("📝 Detailed Data")
        
        display_df = df.drop(columns=["total_due_float", "min_due_float"])
        st.dataframe(
            display_df,
            column_config={
                "minimum_amount_due": st.column_config.TextColumn("Min Due"),
                "total_amount_due": st.column_config.TextColumn("Total Due"),
                "payment_due_date": st.column_config.TextColumn("Due Date"),
                "filename": st.column_config.TextColumn("Source File"),
            },
            use_container_width=True,
            hide_index=True
        )
        
        # --- Exports ---
        col_dl_1, col_dl_2 = st.columns(2)
        
        with col_dl_1:
            csv = display_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name="parsed_statements.csv",
                mime="text/csv",
                use_container_width=True,
            )
            
        with col_dl_2:
            buffer = BytesIO()
            with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                display_df.to_excel(writer, index=False, sheet_name='Statements')
            
            st.download_button(
                label="📥 Download Excel",
                data=buffer.getvalue(),
                file_name="parsed_statements.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True,
            )

else:
    # Empty State
    st.markdown("""
    <div style="text-align: center; padding: 50px; color: #666;">
        <h2>Waiting for Statements...</h2>
        <p>Upload your PDF credit card statements using the sidebar to unlock insights.</p>
    </div>
    """, unsafe_allow_html=True)

