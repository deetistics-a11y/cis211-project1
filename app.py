"""CIS 211 Project #1: AI-assisted learning portfolio."""
import streamlit as st
from planner import REFRESHMENT_PRICES, ROOM_FEES, calculate_event_cost, budget_balance

st.set_page_config(page_title="CIS Learning Portfolio", page_icon="💻", layout="centered")


def home_page():
    st.title("My CIS Learning Portfolio")
    st.caption("A fictional student portfolio created for CIS 211 Project #1.")
    st.write(
        "This portfolio belongs to a fictional Computer Information Systems student who is "
        "building a foundation in programming and technology. The goal is to keep learning "
        "how software works, practice solving problems with Python, and understand how "
        "technology can help people. I am especially interested in learning more about "
        "cybersecurity. This site shares skills from class, earlier coursework, and a small "
        "event-budget application."
    )

    st.subheader("Skills I am developing")
    skills = ["Python basics", "Working with lists and dictionaries", "Using functions", "Testing code", "Building Streamlit interfaces"]
    # A loop keeps the skills display connected to one editable Python list.
    for skill in skills:
        st.write(f"- {skill}")

    st.subheader("Student profile")
    profile = {
        "Program": "Computer Information Systems",
        "Learning focus": "Python and technology",
        "Career interest": "Cybersecurity",
    }
    # The dictionary pairs each profile label with its value for clear display.
    for label, value in profile.items():
        st.write(f"**{label}:** {value}")


def coursework_page():
    st.title("Coursework Showcase")
    st.write("These summaries describe the learning goals of two earlier CIS 211 labs.")

    st.subheader("Lab 4: Publishing a Streamlit page")
    st.write(
        "Lab 4 introduced publishing a Streamlit page and organizing information for people "
        "visiting the app. The work used Python content along with a list and a dictionary "
        "to keep related information organized. It also introduced how a Python program can "
        "be displayed through a simple web interface. This helped me understand how data "
        "structures can make a page easier to update instead of writing every item separately."
    )

    st.subheader("Lab 5: Widgets, functions, and calculations")
    st.write(
        "Lab 5 connected interface controls with Python functions and calculations. It used "
        "widget values as inputs, then displayed results through the Streamlit layout and data "
        "display features. Testing helped check whether the program responded correctly to "
        "different inputs. This helped me see how information entered by a user can move "
        "through a function and become a result on the screen."
    )
    st.caption("These descriptions should be checked against the work you personally completed before submission.")


def planner_page():
    st.title("Campus Event Budget Planner")
    st.caption("Fictional classroom estimate only. This app does not book an event, take payment, or save visitor records.")

    attendees = st.number_input("Attendees", min_value=1, max_value=200, value=20, step=1)
    package = st.selectbox("Refreshment package", list(REFRESHMENT_PRICES.keys()))
    room = st.selectbox("Room", list(ROOM_FEES.keys()))
    budget = st.number_input("Budget ($)", min_value=0.0, max_value=2000.0, value=100.0, step=0.01, format="%.2f")
    show_chart = st.checkbox("Show cost chart", value=True)

    result = calculate_event_cost(attendees, package, room)
    remaining = budget_balance(budget, result["total"])

    st.subheader("Your estimate")
    col1, col2 = st.columns(2)
    col1.metric("Refreshment subtotal", f"${result['subtotal']:.2f}")
    col2.metric("Refreshment discount", f"-${result['discount']:.2f}")
    col3, col4 = st.columns(2)
    col3.metric("Room fee", f"${result['room_fee']:.2f}")
    col4.metric("Total estimate", f"${result['total']:.2f}")
    st.metric("Remaining budget", f"${remaining:.2f}")

    # A zero balance is acceptable; only a negative balance is over budget.
    if remaining >= 0:
        st.success("Within budget")
    else:
        st.error("Over budget")

    components = {
        "Component": ["Refreshments after discount", "Room"],
        "Cost ($)": [round(result["subtotal"] - result["discount"], 2), result["room_fee"]],
    }
    st.subheader("Cost components")
    st.dataframe(components, hide_index=True, use_container_width=True)

    # This explanation is the usability improvement; it clarifies the fixed rules without changing them.
    with st.expander("How this estimate works"):
        st.write("Refreshments are priced per attendee. At 50 or more attendees, the refreshment subtotal receives a 10% discount.")
        st.write("The room fee is a flat event charge and is never discounted. A remaining balance of exactly $0.00 means the budget is enough.")
        st.write("The estimate does not include taxes or extra fees because the assignment does not allow them.")

    if show_chart:
        st.bar_chart(components, x="Component", y="Cost ($)")


nav = st.navigation([
    st.Page(home_page, title="Home", default=True),
    st.Page(coursework_page, title="Coursework", url_path="coursework"),
    st.Page(planner_page, title="Event Planner", url_path="planner"),
])
nav.run()
