import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Enterprise RFP QA", layout="wide")
st.title("📑 Enterprise Multi-RFP QA System")

# -------------------------
# Upload Section
# -------------------------
st.subheader("Upload RFP")

rfp_id_upload = st.text_input("Enter RFP ID (e.g., RFP_001)")
uploaded_file = st.file_uploader("Upload Excel File", type=["xlsx"])

if st.button("Upload"):
    if not rfp_id_upload:
        st.warning("Please enter RFP ID")
    elif not uploaded_file:
        st.warning("Please upload Excel file")
    else:
        try:
            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
            }

            response = requests.post(
                f"{API_URL}/upload",
                params={"rfp_id": rfp_id_upload},
                files=files
            )

            st.write("Status Code:", response.status_code)
            st.write("Raw Response:", response.text)

            if response.status_code == 200:
                data = response.json()
                st.success(data.get("message", "Upload successful"))
            else:
                st.error("Upload failed")

        except Exception as e:
            st.error(f"Error: {e}")

# -------------------------
# Search Section
# -------------------------
st.subheader("Ask Question")

rfp_id_query = st.text_input("Enter RFP ID to Search")
query = st.text_area("Enter your question")

if st.button("Search"):
    if not rfp_id_query:
        st.warning("Please enter RFP ID")
    elif not query:
        st.warning("Please enter question")
    else:
        try:
            response = requests.get(
                f"{API_URL}/ask",
                params={"rfp_id": rfp_id_query, "query": query}
            )

            st.write("Status Code:", response.status_code)
            st.write("Raw Response:", response.text)

            if response.status_code == 200:
                result = response.json()

                if result.get("answer") == "No answer found":
                    st.error("No answer found")
                else:
                    st.success("Match Found")

                    st.markdown("### Matched Question")
                    st.write(result.get("matched_question"))

                    st.markdown("### Answer (Exact RFP Text)")
                    st.write(result.get("answer"))

                    st.markdown("### Confidence Score")
                    st.write(round(result.get("confidence_score", 0), 3))
            else:
                st.error("Search failed")

        except Exception as e:
            st.error(f"Error: {e}")
