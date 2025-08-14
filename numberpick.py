import numpy as np
import streamlit as st
import random

if 'a' not in st.session_state:
    st.session_state.a = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
    
st.title("Number Wheel")
st.write("Numbers:", ", ".join(map(str, st.session_state.a)))

if st.button('pick'):
    if len(st.session_state.a)>0:
        b = random.choice(st.session_state.a)
        st.write(f"You Picked: {b}")
        st.session_state.a = np.delete(st.session_state.a, np.where(st.session_state.a == b))
        
    else:
        st.write("No more numbers to pick!")

