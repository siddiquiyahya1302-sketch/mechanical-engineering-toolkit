import math
import streamlit as st

st.set_page_config(
    page_title="Mechanical Engineering Toolkit",
    page_icon="⚙️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
:root { color-scheme: dark; }
.block-container {max-width: 900px; padding-top: 1.5rem; padding-bottom: 3rem;}
[data-testid="stMetric"] {background: rgba(80,130,180,.10); padding: 14px; border-radius: 12px;}
div.stButton > button {width:100%; border-radius:10px; min-height:2.8rem; font-weight:600;}
</style>
""", unsafe_allow_html=True)

st.title("⚙️ Mechanical Engineering Toolkit")
st.caption("Seven practical calculators • Clear formulas • SI units")
st.info("Educational calculations only. Confirm assumptions, material properties, standards and safety factors before using results for real designs.")

tools = [
    "Shaft Design",
    "Gear Design",
    "Beam Analysis",
    "Thermodynamics",
    "IC Engine",
    "Mechanical Vibrations",
    "Fluid Mechanics",
]
tool = st.selectbox("Choose a calculator", tools)

def result(label, value):
    st.metric(label, value)

def formula(text):
    st.markdown("**Formula used**")
    st.code(text, language="text")

if tool == "Shaft Design":
    st.header("🔩 Shaft Design")
    st.write("Estimate transmitted torque and maximum torsional shear stress for a solid circular shaft.")
    power = st.number_input("Power (kW)", min_value=0.001, value=5.0, step=0.5)
    speed = st.number_input("Rotational speed (rpm)", min_value=1.0, value=1440.0, step=10.0)
    diameter = st.number_input("Shaft diameter (mm)", min_value=0.1, value=25.0, step=1.0)
    if st.button("Calculate shaft results", type="primary"):
        torque = 9550.0 * power / speed
        tau = 16.0 * torque * 1000.0 / (math.pi * diameter**3)
        result("Transmitted torque", f"{torque:.2f} N·m")
        result("Maximum torsional shear stress", f"{tau:.2f} MPa")
        formula("T (N·m) = 9550 × P(kW) / N(rpm)\nτ (MPa) = 16 × T(N·mm) / [π × d(mm)³]")
        st.caption("Assumes steady power transmission and a solid, circular, elastic shaft. Keyways, stress concentrations, fatigue and combined loading are not included.")

elif tool == "Gear Design":
    st.header("⚙️ Gear Design")
    st.write("Basic geometry and speed ratio for a pair of external spur gears.")
    z1 = st.number_input("Driver teeth (Z₁)", min_value=1, value=20, step=1)
    z2 = st.number_input("Driven gear teeth (Z₂)", min_value=1, value=40, step=1)
    n1 = st.number_input("Driver speed (rpm)", min_value=0.1, value=1200.0, step=50.0)
    module = st.number_input("Module (mm)", min_value=0.1, value=2.0, step=0.1)
    if st.button("Calculate gear results", type="primary"):
        ratio = z2 / z1
        n2 = n1 / ratio
        d1, d2 = module*z1, module*z2
        centre = (d1+d2)/2
        result("Gear ratio (driven : driver)", f"{ratio:.3f} : 1")
        result("Driven gear speed", f"{n2:.2f} rpm")
        result("Driver pitch diameter", f"{d1:.2f} mm")
        result("Driven pitch diameter", f"{d2:.2f} mm")
        result("Centre distance", f"{centre:.2f} mm")
        formula("i = Z₂ / Z₁\nN₂ = N₁ × Z₁ / Z₂\nd = m × Z\n a = (d₁ + d₂) / 2")
        st.caption("Assumes standard external spur gears, no profile shift, and ideal speed ratio. Tooth strength, backlash, lubrication and standards are not checked.")

elif tool == "Beam Analysis":
    st.header("📐 Simply Supported Beam")
    st.write("Maximum bending moment and elastic deflection for a simply supported beam.")
    load_type = st.selectbox("Loading type", ["Central point load", "Uniformly distributed load (UDL)"])
    length = st.number_input("Beam span, L (m)", min_value=0.01, value=2.0, step=0.1)
    if load_type == "Central point load":
        load = st.number_input("Central point load, P (N)", min_value=0.0, value=1000.0, step=100.0)
    else:
        load = st.number_input("UDL intensity, w (N/m)", min_value=0.0, value=500.0, step=50.0)
    E = st.number_input("Young's modulus, E (GPa)", min_value=0.001, value=200.0, step=1.0)
    I = st.number_input("Second moment of area, I (mm⁴)", min_value=0.001, value=1_000_000.0, step=10000.0)
    if st.button("Calculate beam results", type="primary"):
        E_nmm2 = E * 1000.0
        Lmm = length * 1000.0
        if load_type == "Central point load":
            M = load * length / 4.0
            delta = load * Lmm**3 / (48.0 * E_nmm2 * I)
            formula("Mmax = P × L / 4\nδmax = P × L³ / (48 × E × I)")
        else:
            M = load * length**2 / 8.0
            w_nmm = load / 1000.0
            delta = 5.0 * w_nmm * Lmm**4 / (384.0 * E_nmm2 * I)
            formula("Mmax = w × L² / 8\nδmax = 5 × w × L⁴ / (384 × E × I)")
        result("Maximum bending moment", f"{M:.2f} N·m")
        result("Maximum deflection", f"{delta:.3f} mm")
        st.caption("Assumes a prismatic, linearly elastic beam, small deflection, ideal simple supports and the stated loading only. Shear deflection and self-weight are ignored.")

elif tool == "Thermodynamics":
    st.header("🌡️ Thermodynamics")
    st.write("Ideal-gas sensible heat and constant-pressure boundary work using constant specific heats.")
    mass = st.number_input("Gas mass, m (kg)", min_value=0.001, value=1.0, step=0.1)
    cp = st.number_input("Specific heat at constant pressure, cp (kJ/kg·K)", min_value=0.001, value=1.005, step=0.01, format="%.4f")
    gas_R = st.number_input("Gas constant, R (kJ/kg·K)", min_value=0.001, value=0.287, step=0.01, format="%.4f")
    t1 = st.number_input("Initial temperature (°C)", value=20.0, step=5.0)
    t2 = st.number_input("Final temperature (°C)", value=100.0, step=5.0)
    if st.button("Calculate thermodynamics", type="primary"):
        dt = t2-t1
        q = mass*cp*dt
        work = mass*gas_R*dt
        cv = cp-gas_R
        result("Temperature change", f"{dt:.2f} K")
        result("Heat transfer at constant pressure", f"{q:.3f} kJ")
        result("Boundary work at constant pressure", f"{work:.3f} kJ")
        result("Specific heat at constant volume (cp − R)", f"{cv:.4f} kJ/kg·K")
        formula("Q = m × cp × (T₂ − T₁)\nW = m × R × (T₂ − T₁)\ncv = cp − R")
        st.caption("Positive values indicate heat added/work done by the gas for heating. Assumes an ideal gas, constant specific heats and a constant-pressure process.")

elif tool == "IC Engine":
    st.header("🚗 IC Engine Performance")
    st.write("Calculate brake power, mechanical efficiency and brake specific fuel consumption.")
    torque = st.number_input("Brake torque (N·m)", min_value=0.0, value=50.0, step=1.0)
    rpm = st.number_input("Engine speed (rpm)", min_value=0.1, value=1500.0, step=50.0)
    ip = st.number_input("Indicated power (kW)", min_value=0.0, value=10.0, step=0.5)
    fuel = st.number_input("Fuel consumption (kg/hour)", min_value=0.0, value=2.0, step=0.1)
    if st.button("Calculate engine results", type="primary"):
        bp = 2.0*math.pi*rpm*torque/60000.0
        result("Brake power", f"{bp:.3f} kW")
        if ip > 0:
            result("Mechanical efficiency", f"{(bp/ip)*100.0:.2f} %")
        else:
            st.warning("Enter indicated power greater than zero to calculate mechanical efficiency.")
        if bp > 0:
            bsfc = fuel/bp
            result("Brake specific fuel consumption", f"{bsfc:.4f} kg/kWh")
        else:
            st.warning("Brake power is zero, so BSFC cannot be calculated.")
        formula("BP (kW) = 2π × N(rpm) × T(N·m) / 60000\nηmech (%) = BP / IP × 100\nBSFC (kg/kWh) = fuel flow (kg/h) / BP (kW)")
        st.caption("Assumes torque is measured at the crankshaft and fuel flow is in kg/hour. Results do not replace a full engine test or emissions assessment.")

elif tool == "Mechanical Vibrations":
    st.header("〰️ Mechanical Vibrations")
    st.write("Undamped natural frequency, damping ratio and damped natural frequency for a single-degree-of-freedom system.")
    mass = st.number_input("Mass, m (kg)", min_value=0.001, value=10.0, step=0.5)
    stiffness = st.number_input("Spring stiffness, k (N/m)", min_value=0.001, value=10000.0, step=500.0)
    damping = st.number_input("Viscous damping coefficient, c (N·s/m)", min_value=0.0, value=50.0, step=5.0)
    if st.button("Calculate vibration results", type="primary"):
        wn = math.sqrt(stiffness/mass)
        fn = wn/(2.0*math.pi)
        cc = 2.0*math.sqrt(stiffness*mass)
        zeta = damping/cc
        result("Undamped natural frequency", f"{fn:.3f} Hz")
        result("Natural angular frequency", f"{wn:.3f} rad/s")
        result("Critical damping coefficient", f"{cc:.3f} N·s/m")
        result("Damping ratio", f"{zeta:.4f}")
        if zeta < 1:
            wd = wn*math.sqrt(1-zeta**2)
            result("Damped natural frequency", f"{wd/(2*math.pi):.3f} Hz")
            state = "Underdamped"
        elif math.isclose(zeta, 1.0, rel_tol=1e-6):
            state = "Critically damped"
        else:
            state = "Overdamped"
        st.success(f"System classification: {state}")
        formula("ωn = √(k/m)\nfn = ωn / (2π)\ncc = 2√(km)\nζ = c / cc\nωd = ωn√(1 − ζ²), for ζ < 1")
        st.caption("Assumes a linear single-degree-of-freedom mass-spring-damper system with viscous damping.")

elif tool == "Fluid Mechanics":
    st.header("💧 Fluid Mechanics")
    st.write("Calculate Reynolds number, flow rate and pressure drop in a circular pipe.")
    rho = st.number_input("Fluid density, ρ (kg/m³)", min_value=0.001, value=1000.0, step=10.0)
    velocity = st.number_input("Mean flow velocity, V (m/s)", min_value=0.0, value=2.0, step=0.1)
    diameter = st.number_input("Pipe internal diameter, D (mm)", min_value=0.1, value=50.0, step=1.0)
    mu = st.number_input("Dynamic viscosity, μ (Pa·s)", min_value=0.000001, value=0.001, format="%.6f")
    pipe_length = st.number_input("Pipe length, L (m)", min_value=0.0, value=20.0, step=1.0)
    if st.button("Calculate fluid results", type="primary"):
        D = diameter/1000.0
        Re = rho*velocity*D/mu
        area = math.pi*D**2/4.0
        flow = velocity*area
        result("Reynolds number", f"{Re:.0f}")
        result("Volumetric flow rate", f"{flow*1000:.3f} L/s")
        if Re == 0:
            st.info("At zero velocity, frictional pressure drop is zero.")
        else:
            if Re < 2300:
                f = 64.0/Re
                regime = "Laminar"
            elif Re < 4000:
                f = None
                regime = "Transitional"
            else:
                f = 0.25/(math.log10(5.74/(Re**0.9))**2)
                regime = "Turbulent (Swamee–Jain, smooth-pipe approximation)"
            st.write(f"**Flow regime:** {regime}")
            if f is None:
                st.warning("Flow is transitional (approximately Re 2300–4000); friction factor and pressure drop are not estimated.")
            else:
                dp = f*(pipe_length/D)*(rho*velocity**2/2.0)
                result("Darcy friction factor", f"{f:.5f}")
                result("Pressure drop", f"{dp:.2f} Pa")
                result("Pressure drop", f"{dp/1000.0:.4f} kPa")
        formula("Re = ρVD / μ\nQ = V × (πD²/4)\nΔp = f × (L/D) × (ρV²/2)\nLaminar: f = 64/Re\nTurbulent: Swamee–Jain approximation")
        st.caption("Uses Darcy–Weisbach. Turbulent friction estimate assumes a hydraulically smooth pipe; fittings, elevation, roughness and minor losses are excluded.")

st.divider()
st.caption("Mechanical Engineering Toolkit • For learning and preliminary estimates. Independently verify calculations before engineering use.")
