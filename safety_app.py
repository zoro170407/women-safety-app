import streamlit as st
import datetime

# --- UI Setup ---
st.set_page_config(page_title="Guardian Angel AI", page_icon="🛡️")

st.title("🛡️ Guardian Angel: AI Safety Assistant")
st.markdown("---")

# --- Emergency Section ---
col1, col2 = st.columns(2)
with col1:
    if st.button("🚨 SEND EMERGENCY SOS", use_container_width=True):
        st.error("SOS Triggered! Notifying emergency contacts and local authorities...")
        st.toast("Location shared: 12.9716° N, 77.5946° E")

with col2:
    if st.button("📞 CALL WOMEN HELPLINE", use_container_width=True):
        st.info("Initiating call to 1091...")

# --- AI Assistant Feature ---
st.subheader("💬 AI Safety Guide")
user_input = st.text_input("Describe your situation (e.g., 'I am being followed'):")

if user_input:
    # Simulated AI logic (In a real app, connect to OpenAI/Gemini API here)
    if "follow" in user_input.lower():
        st.warning("Action Plan: Head to the nearest brightly lit public area (shop, cafe). Do not go home immediately. Call a friend or the police.")
    else:
        st.success("Stay alert. Keep your phone in hand and stay in populated areas.")

# --- Safety Checklist ---
with st.expander("📝 Evening Safety Checklist"):
    st.write("- [ ] Share live location via WhatsApp/Maps")
    st.write("- [ ] Check phone battery level (>50%)")
    st.write("- [ ] Note down the vehicle/cab number")