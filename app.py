import streamlit as st

st.set_page_config(page_title="Software Job Application Form", page_icon="💼", layout="centered")

# ---- PAGE NAVIGATION USING SESSION STATE ----
if "page" not in st.session_state:
    st.session_state.page = "form"   # first page

# ---- PAGE 1: APPLICATION FORM ----
if st.session_state.page == "form":

    st.title("💼 Software Job Application Form")
    st.write("Fill out the details below to apply for software job roles.")

    with st.form("job_application_form", clear_on_submit=False):

        # Personal Details
        st.header("👤 Personal Details")
        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        phone = st.text_input("Phone Number")
        location = st.text_input("Current Location (City, Country)")

        # Education Details
        st.header("🎓 Education Details")
        degree = st.selectbox("Highest Degree", ["B.Tech", "B.E", "M.Tech", "MCA", "B.Sc", "Other"])
        branch = st.text_input("Branch / Specialization (e.g., CSE, ECE, IT)")
        college = st.text_input("College / University Name")
        year_pass = st.number_input("Year of Passing", min_value=2000, max_value=2030, step=1)

        # Skills
        st.header("🛠 Technical Skills")
        skills = st.text_area("List your technical skills (Python, Java, SQL, HTML, etc.)")
        experience = st.selectbox("Experience Level", ["Fresher", "0-1 years", "1-3 years", "3+ years"])

        # Project Details
        st.header("📂 Project Details")
        project_title = st.text_input("Project Title")
        project_description = st.text_area("Short Description of Your Project")
        github_link = st.text_input("GitHub Repository Link (Optional)")

        # Resume Upload
        st.header("📄 Upload Resume")
        resume = st.file_uploader("Upload PDF Resume", type=["pdf"])

        # Submit Button
        submit = st.form_submit_button("Submit Application")

    # After clicking submit
    if submit:
        if name.strip() == "" or email.strip() == "" or phone.strip() == "":
            st.error("❗ Please fill all required fields (Name, Email, Phone).")
        else:
            # Go to next page
            st.session_state.page = "completed"
            st.rerun()


# ---- PAGE 2: APPLICATION COMPLETED ----
elif st.session_state.page == "completed":
    st.title("✅ Application Completed")
    st.write("🎉 Your software job application has been successfully submitted!")
    st.write("Thank you for applying. We will review your profile and contact you soon.")
