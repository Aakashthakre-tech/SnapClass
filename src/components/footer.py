# import streamlit as st
# import base64
# def footer_home():
#   with open("AS_Company.png", "rb") as image_file:
#         encoded_image = base64.b64encode(image_file.read()).decode()
#   st.markdown(f"""
#         <div style="margin-top:2rem; display: flex; gap:6px; justify-content:center; items-align:center">
#           <img src="data:image/png;base64,{encoded_image}" style= "height:150px; border-radius:20px;"/>
          

              
#               """, unsafe_allow_html=True)

# def footer_dashboard():
#       with open("AS_Company.png", "rb") as image_file:
#             encoded_image = base64.b64encode(image_file.read()).decode()
#       st.markdown(f"""
#             <div style="margin-top:2rem; display: flex; gap:6px; justify-content:center; items-align:center">
#             <img src="data:image/png;base64,{encoded_image}" style= "height:150px; border-radius:20px;"/>
            

                  
#                   """, unsafe_allow_html=True)





import streamlit as st

def footer_home():
    st.markdown("""
        <div style="
            width: 100%;
            margin-top: 20px;
            padding: 15px 0;
            background: transparent;
            text-align: center;
            border-top: 1px solid rgba(128,128,128,0.25);
        ">
            <div style="
                display: flex;
                justify-content: center;
                align-items: center;
                gap: 8px;
            ">
                <span style="font-size: 22px; font-weight: 800; color: #3449C9;">S</span>
                <span style="font-size: 16px; font-weight: 600; color: #334155;">SnapClass</span>
                <span style="color: #94A3B8;">|</span>
                <span style="font-size: 13px; color: #64748B;">Made by Aakash</span>
            </div>
        </div>
    """, unsafe_allow_html=True)


def footer_dashboard():
    st.markdown("""
        <div style="
            width: 100%;
            margin-top: 20px;
            padding: 15px 0;
            background: transparent;
            text-align: center;
            border-top: 1px solid rgba(128,128,128,0.25);
        ">
            <div style="
                display: flex;
                justify-content: center;
                align-items: center;
                gap: 8px;
            ">
                <span style="font-size: 22px; font-weight: 800; color: #3449C9;">S</span>
                <span style="font-size: 16px; font-weight: 600; color: #334155;">SnapClass</span>
                <span style="color: #94A3B8;">|</span>
                <span style="font-size: 13px; color: #64748B;">Made by Aakash</span>
            </div>
        </div>
    """, unsafe_allow_html=True)
