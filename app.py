
import streamlit as st
import math

st.set_page_config(
    page_title="Mechanical Engineering Toolkit",
    page_icon="⚙️",
    layout="centered"
)

st.title("⚙️ Mechanical Engineering Toolkit")
st.subheader("Shaft Design Calculator")

st.write(
    "Calculate torque and maximum torsional "
    "shear stress in a solid circular shaft."
)

st.divider()

st.header("Enter Engineering Data")

power = st.number_input(
    "Power (kW)",
    min_value=0.01,
    value=5.0,
    step=0.5
)

speed = st.number_input(
    "Rotational Speed (RPM)",
    min_value=1.0,
    value=1440.0,
    step=10.0
)

diameter = st.number_input(
    "Shaft Diameter (mm)",
    min_value=0.1,
    value=25.0,
    step=1.0
)

if st.button("Calculate", type="primary"):

    # Calculate torque in N-m
    torque = (9550 * power) / speed

    # Convert torque into N-mm
    torque_nmm = torque * 1000

    # Calculate maximum shear stress in MPa
    shear_stress = (
        16 * torque_nmm /
        (math.pi * diameter**3)
    )

    st.divider()
    st.header("Calculation Results")

    st.metric("Torque", f"{torque:.2f} N-m")

    st.metric(
        "Maximum Shear Stress",
        f"{shear_stress:.2f} MPa"
    )

    st.success("Calculation completed!")

    st.caption(
        "Educational tool only. Verify engineering "
        "design requirements before practical use."
    )
