import streamlit as st

ABS_ZERO_C = -273.15

def to_c(val, unit):
    if unit == 'C': return max(val, ABS_ZERO_C)
    if unit == 'F': return (max(val, ABS_ZERO_C * 1.8 + 32.0) - 32.0) / 1.8
    if unit == 'K': return max(val, 0.0) - 273.15

def from_c(c_val, unit):
    if unit == 'C': return c_val
    if unit == 'F': return c_val * 1.8 + 32.0
    if unit == 'K': return c_val + 273.15

if "celsius" not in st.session_state:
    st.session_state.celsius = 0.0

def make_update(unit, key):
    def callback():
        st.session_state.celsius = to_c(st.session_state[key], unit)
    return callback

st.title("🌡️ ThermoSync")

c_val = st.session_state.celsius
f_val = from_c(c_val, 'F')
k_val = from_c(c_val, 'K')

st.number_input("Celsius (°C)", value=float(c_val), step=1.0, format="%.2f", key="c_in", on_change=make_update('C', 'c_in'))
st.number_input("Fahrenheit (°F)", value=float(f_val), step=1.0, format="%.2f", key="f_in", on_change=make_update('F', 'f_in'))
st.number_input("Kelvin (K)", value=float(k_val), step=1.0, format="%.2f", key="k_in", on_change=make_update('K', 'k_in'))

col1, col2, col3 = st.columns(3)
col1.metric("Celsius", f"{c_val:.2f} °C")
col2.metric("Fahrenheit", f"{f_val:.2f} °F")
col3.metric("Kelvin", f"{k_val:.2f} K")
