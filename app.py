
import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

# Professional CSS
st.markdown("""
<style>
.main {
    background-color: #f0f4f8;
}
h1 {
    color: #17365D;
    text-align: center;
    font-size: 40px;
}
h2, h3 {
    color: #234E70;
}
[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.1);
}
[data-testid="stMetricValue"] {
    color: #17365D;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("🎓 Student Performance Analysis Dashboard")
st.write("Analyze student marks and academic performance.")

# Load Dataset
df = pd.read_csv("students.csv")

subjects = ["Math", "Science", "English", "Computer"]

# Calculate Total and Average
df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1)

# Pass or Fail
df["Result"] = df["Average"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)
# Grade Calculation
def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    elif avg >= 40:
        return "E"
    else:
        return "F"

df["Grade"] = df["Average"].apply(calculate_grade)

# Dashboard Metrics
st.subheader("📊 Overall Performance")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", len(df))
col2.metric("Average Marks", round(df["Average"].mean(), 2))
col3.metric("Highest Marks", df["Total"].max())
col4.metric("Passed Students", len(df[df["Result"] == "Pass"]))

# Search Student
st.subheader("🔍 Search Student")

search = st.text_input("Enter Student Name")

if search:
    filtered_df = df[df["Name"].str.contains(search, case=False)]
else:
    filtered_df = df

st.dataframe(filtered_df, width="stretch")

# Download Report
st.subheader("📥 Download Student Report")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV Report",
    data=csv,
    file_name="student_performance_report.csv",
    mime="text/csv"
)

# Topper
st.subheader("🏆 Topper")

topper = df.loc[df["Total"].idxmax()]

st.success(
    f"Topper: {topper['Name']} | Total Marks: {topper['Total']}"
)

# Subject Performance
st.subheader("📚 Subject Wise Performance")

subject_average = df[subjects].mean()

st.bar_chart(subject_average)

# Individual Student Performance
st.subheader("📈 Individual Student Performance")

student = st.selectbox("Select Student", df["Name"])

student_data = df[df["Name"] == student]

st.bar_chart(student_data[subjects].T)

# Pass Fail Analysis
st.subheader("✅ Pass / Fail Analysis")

result_count = df["Result"].value_counts()

st.bar_chart(result_count)

st.success("Dashboard Created Successfully! 🎉")
# Student Comparison
st.subheader("⚖️ Student Performance Comparison")

col1, col2 = st.columns(2)

with col1:
    student1 = st.selectbox(
        "Select First Student",
        df["Name"],
        key="student1"
    )

with col2:
    student2 = st.selectbox(
        "Select Second Student",
        df["Name"],
        index=1,
        key="student2"
    )

if student1 == student2:
    st.warning("Please select two different students.")

else:
    s1 = df[df["Name"] == student1].iloc[0]
    s2 = df[df["Name"] == student2].iloc[0]

    comparison = pd.DataFrame({
        student1: s1[subjects],
        student2: s2[subjects]
    })

    st.bar_chart(comparison)

    st.write("### Comparison Result")

    if s1["Total"] > s2["Total"]:
        st.success(f"{student1} has higher marks.")
    else:
        st.success(f"{student2} has higher marks.")
# Grade Analysis
st.subheader("🏅 Grade Distribution")

grade_count = df["Grade"].value_counts().sort_index()

st.bar_chart(grade_count)

st.write("Grade-wise Student Count:")
st.dataframe(grade_count)
# Students Needing Improvement
st.subheader("⚠️ Students Needing Improvement")

improvement_df = df[df["Average"] < 60]

if not improvement_df.empty:
    st.dataframe(
        improvement_df[["Name", "Average", "Grade", "Result"]],
        width="stretch"
    )
else:
    st.success("All students are performing well!")
    # Top 3 Students
st.subheader("🏆 Top 3 Students Leaderboard")

top_students = df.nlargest(3, "Total")

st.dataframe(
    top_students[["Name", "Total", "Average", "Grade"]],
    width="stretch"
)
# Subject-wise Highest Scorer
st.subheader("🥇 Subject-wise Highest Scorer")

for subject in subjects:
    highest_index = df[subject].idxmax()
    highest_student = df.loc[highest_index, "Name"]
    highest_marks = df.loc[highest_index, subject]

    st.write(
        f"**{subject}:** {highest_student} - {highest_marks} Marks"
    )