
import streamlit as st
import csv
import os

st.set_page_config(
    page_title="Campus Lost & Found",
    page_icon="🔎",
    layout="wide"
)

FILE = "reports.csv"
FIELDS = ["Type", "Item", "Description", "Location", "Contact", "Status"]

def load_reports():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def save_reports(reports):
    with open(FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(reports)

st.title("🔎 Campus Lost & Found")
st.write("A simple platform to reunite students with their lost belongings.")

reports = load_reports()

tab1, tab2 = st.tabs(["📢 Report an Item", "🔍 Find Items"])

with tab1:
    st.subheader("Submit a Lost or Found Report")

    with st.form("report_form"):
        item_type = st.selectbox("Report type", ["Lost", "Found"])
        item = st.text_input("Item name")
        description = st.text_area("Description")
        location = st.text_input("Location")
        contact = st.text_input("Contact information (optional)")
        submitted = st.form_submit_button("Submit Report")

        if submitted:
            if item.strip() and location.strip():
                reports.append({
                    "Type": item_type,
                    "Item": item,
                    "Description": description,
                    "Location": location,
                    "Contact": contact,
                    "Status": "Open"
                })
                save_reports(reports)
                st.success("Your report has been submitted!")
                st.rerun()
            else:
                st.error("Please enter the item name and location.")

with tab2:
    st.subheader("Browse Campus Reports")

    search = st.text_input("Search for an item")
    category = st.selectbox("Filter by type", ["All", "Lost", "Found"])

    filtered = reports

    if category != "All":
        filtered = [r for r in filtered if r["Type"] == category]

    if search:
        filtered = [
            r for r in filtered
            if search.lower() in (
                r["Item"] + " " + r["Description"] + " " + r["Location"]
            ).lower()
        ]

    st.metric("Total Reports", len(reports))

    if filtered:
        for report in filtered:
            with st.container(border=True):
                st.subheader(report["Item"])
                st.write("**Type:**", report["Type"])
                st.write("**Description:**", report["Description"])
                st.write("**Location:**", report["Location"])
                st.write("**Status:**", report["Status"])
                if report["Contact"]:
                    st.write("**Contact:**", report["Contact"])
    else:
        st.info("No matching reports found yet.")

st.caption("Campus Lost & Found | Student Project")
