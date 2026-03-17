import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from datetime import datetime

# Configuration
BASE_URL = "http://localhost:8001"

st.set_page_config(page_title="Placement Manager", layout="wide")

st.title("🎓 Student Placement Management System")

# Navigation
tabs = st.tabs(["📊 Dashboard", "👨‍🎓 Students", "🏢 Companies", "💼 Placements"])

# helper to fetch data
def fetch_data(endpoint):
    try:
        response = requests.get(f"{BASE_URL}/{endpoint}")
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        st.error(f"Backend error: {str(e)}")
    return None

# --- DASHBOARD TAB ---
with tabs[0]:
    st.header("Placement Analytics")
    stats = fetch_data("placement/stats")
    
    if isinstance(stats, dict):
        col1, col2, col3, col4, col5 = st.columns(5)
        col1.metric("Total Students", stats.get("total_students", 0))
        col2.metric("Placed Students", stats.get("placed_students", 0))
        col3.metric("Unplaced Students", stats.get("unplaced_students", 0))
        col4.metric("Highest Package", f"₹{stats.get('highest_package', 0):.2f}L")
        col5.metric("Avg Package", f"₹{stats.get('average_package', 0):.2f}L")


        # Visualization
        if stats["total_students"] > 0:
            df_pie = pd.DataFrame({
                "Category": ["Placed", "Unplaced"],
                "Count": [stats["placed_students"], stats["unplaced_students"]]
            })
            fig = px.pie(df_pie, values="Count", names="Category", title="Placement Status Distribution", color_discrete_sequence=px.colors.qualitative.Pastel)
            st.plotly_chart(fig, use_container_width=True)

# --- STUDENTS TAB ---
with tabs[1]:
    st.header("Student Management")
    
    with st.expander("➕ Add New Student"):
        with st.form("add_student"):
            name = st.text_input("Name")
            dept = st.selectbox("Department", ["CSE", "ECE", "ME", "CE", "EEE", "IT"])
            cgpa = st.number_input("CGPA", min_value=0.0, max_value=10.0, step=0.01)
            email = st.text_input("Email")
            phone = st.text_input("Phone")
            submit = st.form_submit_button("Add Student")
            
            if submit:
                payload = {
                    "name": name,
                    "department": dept,
                    "cgpa": cgpa,
                    "email": email,
                    "phone": phone
                }
                res = requests.post(f"{BASE_URL}/students", json=payload)
                if res.status_code == 200:
                    st.success("Student added successfully!")
                    st.rerun()
                else:
                    st.error(f"Error: {res.text}")

    students = fetch_data("students")
    if students:
        df_students = pd.DataFrame(students)
        st.dataframe(df_students[["id", "name", "department", "cgpa", "email", "placement_status"]], use_container_width=True)

# --- COMPANIES TAB ---
with tabs[2]:
    st.header("Company Management")
    
    with st.expander("➕ Add New Company"):
        with st.form("add_company"):
            c_name = st.text_input("Company Name")
            role = st.text_input("Role")
            package = st.number_input("Package (LPA)", min_value=0.0, step=0.1)
            location = st.text_input("Location")
            submit_c = st.form_submit_button("Add Company")
            
            if submit_c:
                payload = {
                    "name": c_name,
                    "role": role,
                    "package": package,
                    "location": location
                }
                res = requests.post(f"{BASE_URL}/companies", json=payload)
                if res.status_code == 200:
                    st.success("Company added successfully!")
                    st.rerun()
                else:
                    st.error(f"Error: {res.text}")

    companies = fetch_data("companies")
    if companies:
        st.dataframe(pd.DataFrame(companies), use_container_width=True)

# --- PLACEMENTS TAB ---
with tabs[3]:
    st.header("Record Placement")
    
    unplaced = fetch_data("placements/unplaced") or []
    all_companies = fetch_data("companies") or []
    
    if not unplaced:
        st.info("No unplaced students found.")
    elif not all_companies:
        st.info("No companies found. Please add a company first.")
    else:
        with st.form("record_placement"):
            student_choice = st.selectbox("Select Student", options=[s["id"] for s in unplaced], format_func=lambda x: next(s["name"] for s in unplaced if s["id"] == x))
            company_choice = st.selectbox("Select Company", options=[c["id"] for c in all_companies], format_func=lambda x: next(c["name"] for c in all_companies if c["id"] == x))
            
            # Auto-fill package from company
            comp = next(c for c in all_companies if c["id"] == company_choice)
            salary = st.number_input("Salary Package (LPA)", value=float(comp["package"]))
            
            submit_p = st.form_submit_button("Confirm Placement")
            
            if submit_p:
                payload = {
                    "student_id": student_choice,
                    "company_id": company_choice,
                    "salary_package": salary
                }
                res = requests.post(f"{BASE_URL}/placements", json=payload)
                if res.status_code == 200:
                    st.success("Placement recorded successfully!")
                    st.rerun()
                else:
                    st.error(f"Error: {res.text}")

    st.subheader("Placed Students")
    placed = fetch_data("placements/placed") or []
    if placed:
        st.dataframe(pd.DataFrame(placed)[["id", "name", "department", "placement_status"]], use_container_width=True)

