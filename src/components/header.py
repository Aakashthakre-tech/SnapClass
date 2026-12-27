import streamlit as st
import base64
def header_home():
  with open("Snap_Class.png", "rb") as image_file:
        encoded_image = base64.b64encode(image_file.read()).decode()
  st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content: center; margin-bottom:30px; margin-top:30px">
          <img src="data:image/png;base64,{encoded_image}" style= "height:100px; border-radius:20px;"/>
          <h1 style='text-aligh:center; color:#E0E3FF'>SNAP<br/>CLASS</h1>
        </div>

              
              """, unsafe_allow_html=True)



def header_dashboard():
  with open("Snap_Class.png", "rb") as image_file:
        encoded_image = base64.b64encode(image_file.read()).decode()
  st.markdown(f"""
        <div style="display:flex; align-items:center; justify-content: center; gap:10px; margin-top:30px">
          <img src="data:image/png;base64,{encoded_image}" style= "height:85px; border-radius:20px;"/>
          <h2 style='text-aligh:left; color:#5865F2;'>SNAP<br/>CLASS</h2>
        </div>

              
              """, unsafe_allow_html=True)