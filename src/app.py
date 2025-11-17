import streamlit as st
import time
from database import init_db, add_user, get_user_count

# Set page configuration
st.set_page_config(
    page_title="Add User Form",
    page_icon="🚀",
    layout="wide"
)

# Main app
def main():
    st.title("Add User Form 🚀")
    st.write("Please fill out the form below to add a new user.")

    # Initialize session state for success message and form counter
    if 'show_success' not in st.session_state:
        st.session_state.show_success = False
        st.session_state.last_user_id = None
    if 'form_key' not in st.session_state:
        st.session_state.form_key = 0

    # Display success message if flag is set
    if st.session_state.show_success:
        st.success(f"User added successfully! (ID: {st.session_state.last_user_id})")
        st.balloons()
        st.session_state.show_success = False
        st.session_state.last_user_id = None

    # Display user count
    try:
        user_count = get_user_count()
        st.info(f"Total users in database: {user_count}")
    except:
        st.info("Total users in database: 0")

    # Create form with dynamic key to reset it
    with st.form(key=f"user_form_{st.session_state.form_key}"):
        st.subheader("User Information")

        # Personal Information
        col1, col2 = st.columns(2)

        with col1:
            first_name = st.text_input("First Name*", placeholder="Enter first name")
            last_name = st.text_input("Last Name*", placeholder="Enter last name")
            email = st.text_input("Email*", placeholder="user@example.com")

        with col2:
            age = st.number_input("Age*", min_value=1, max_value=120, value=25)
            phone = st.text_input("Phone Number", placeholder="+1 (555) 123-4567")
            date_of_birth = st.date_input("Date of Birth")

        # Address Information
        st.subheader("Address")
        address_line1 = st.text_input("Address Line 1*", placeholder="Street address")
        address_line2 = st.text_input("Address Line 2", placeholder="Apartment, suite, etc. (optional)")

        col3, col4, col5 = st.columns(3)
        with col3:
            city = st.text_input("City*", placeholder="City")
        with col4:
            state = st.text_input("State/Province*", placeholder="State")
        with col5:
            zip_code = st.text_input("ZIP/Postal Code*", placeholder="12345")

        country = st.text_input("Country*", placeholder="Country")

        # Submit button
        submitted = st.form_submit_button("Submit User")

        if submitted:
            # Validate required fields
            if not all([first_name, last_name, email, address_line1, city, state, zip_code, country]):
                st.error("Please fill out all required fields (marked with *)")
            else:
                try:
                    # Save to database
                    user_id = add_user(
                        first_name, last_name, email, age, phone, date_of_birth,
                        address_line1, address_line2, city, state, zip_code, country
                    )

                    # Set success flag, increment form counter, and rerun to clear form
                    st.session_state.show_success = True
                    st.session_state.last_user_id = user_id
                    st.session_state.form_key += 1
                    st.rerun()
                except Exception as e:
                    st.error(f"Error saving to database: {str(e)}")

if __name__ == "__main__":
    # Initialize database on startup
    init_db()
    main()
