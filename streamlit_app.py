import streamlit as st

st.set_page_config(page_title="Interactive Calculator", page_icon="🧮")

st.title("🧮 Interactive Calculator")
st.write("Welcome to my Python Calculator!")
st.write("Calculate and convert units easily.")

menu = st.selectbox(
    "Choose an Operation",
    [
        "Addition",
        "Subtraction",
        "Multiplication",
        "Division",
        "KM to Miles",
        "Celsius to Fahrenheit",
        "KG to Pounds"
    ]
)

if menu in ["Addition", "Subtraction", "Multiplication", "Division"]:
    st.subheader(menu)

    a = st.number_input("Enter First Number", value=0.0)
    b = st.number_input("Enter Second Number", value=0.0)

    if st.button("Calculate"):
        if menu == "Addition":
            result = a + b
            st.success(f"Result: {result}")

        elif menu == "Subtraction":
            result = a - b
            st.success(f"Result: {result}")

        elif menu == "Multiplication":
            result = a * b
            st.success(f"Result: {result}")

        elif menu == "Division":
            if b == 0:
                st.error("Cannot divide by zero!")
            else:
                result = a / b
                st.success(f"Result: {result}")

else:
    st.subheader(menu)
    value = st.number_input("Enter Value", value=0.0)

    if st.button("Convert"):
        if menu == "KM to Miles":
            result = value * 0.621371
            st.success(f"{value} KM = {result:.4f} Miles")

        elif menu == "Celsius to Fahrenheit":
            result = (value * 9/5) + 32
            st.success(f"{value}°C = {result:.2f}°F")

        elif menu == "KG to Pounds":
            result = value * 2.20462
            st.success(f"{value} KG = {result:.4f} Pounds")

st.divider()
st.caption("Developed using Python and Streamlit")
