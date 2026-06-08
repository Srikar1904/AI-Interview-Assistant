import streamlit as st

st.title("AI Interview Assistant")

name = st.text_input("Enter your name")
branch = st.text_input("Enter your branch")
cgpa = st.number_input(
    "Enter your CGPA",
    min_value=0.0,
    max_value=10.0,
    step=0.1
)
project = st.text_input("Enter your project")

skills = st.text_area(
    "Enter your skills (comma separated)"
)

if st.button("Generate Resume Summary"):

    skills_list = skills.split(",")

    st.subheader("Resume Summary")

    st.write("Name:", name)
    st.write("Branch:", branch)
    st.write("CGPA:", cgpa)
    st.write("Project:", project)
    st.write("Skills:")

    for skill in skills_list:
        st.write("-", skill.strip())
#New file_upload feature
uploaded_file = st.file_uploader("Upload your resume (PDF or DOCX)", type=["pdf", "docx"])
if uploaded_file is not None:
    st.write("File uploaded successfully!")
    st.write("Filename:", uploaded_file.name)
    
