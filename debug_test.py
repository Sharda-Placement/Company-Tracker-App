import streamlit as st

st.title("🔍 Google Sheets Debug Test")

try:
    import gspread
    from google.oauth2.service_account import Credentials
    st.success("✅ gspread imported OK")
except Exception as e:
    st.error(f"❌ Import failed: {e}")
    st.stop()

st.subheader("Step 1: Secrets check")
try:
    sa = st.secrets["gcp_service_account"]
    st.success(f"✅ Secrets found — project_id: {sa['project_id']}")
    st.success(f"✅ client_email: {sa['client_email']}")
except Exception as e:
    st.error(f"❌ Secrets error: {e}")
    st.stop()

st.subheader("Step 2: Google Auth check")
try:
    creds = Credentials.from_service_account_info(
        dict(st.secrets["gcp_service_account"]),
        scopes=["https://www.googleapis.com/auth/spreadsheets",
                "https://www.googleapis.com/auth/drive"])
    client = gspread.authorize(creds)
    st.success("✅ Google auth successful!")
except Exception as e:
    st.error(f"❌ Auth failed: {e}")
    st.stop()

st.subheader("Step 3: Open Google Sheet")
try:
    sheet_id = st.secrets["google_sheet"]["sheet_id"]
    st.info(f"Sheet ID: {sheet_id}")
    sh = client.open_by_key(sheet_id)
    st.success(f"✅ Sheet opened: {sh.title}")
    worksheets = sh.worksheets()
    st.success(f"✅ Worksheets: {[ws.title for ws in worksheets]}")
except Exception as e:
    st.error(f"❌ Sheet open failed: {e}")
    st.stop()

st.subheader("Step 4: Managers sheet test")
try:
    ws = sh.worksheet("Managers")
    st.success("✅ Managers sheet found!")
    data = ws.get_all_values()
    st.info(f"Current data: {data}")
except Exception as e:
    st.error(f"❌ Managers sheet error: {e}")

st.subheader("✅ All tests done!")
