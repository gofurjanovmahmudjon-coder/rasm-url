import requests
import streamlit as st

st.title("🔗 Rasmni Linkga (Havolaga) Aylantiruvchi")
st.write("Rasm yuklang — men uni internetga joylab, tayyor havola beraman.")

yuklangan_rasm = st.file_uploader("Rasmni tanlang (JPG, PNG, GIF):", type=["jpg", "jpeg", "png", "gif"])

if yuklangan_rasm is not None:
    st.image(yuklangan_rasm, caption="Tanlangan rasm", width=250)
    
    if st.button("Havola yaratish"):
        with st.spinner("Rasm yuklanmoqda, biroz kuting..."):
            try:
                javob = requests.post(
                    "https://catbox.moe",
                    data={"reqtype": "fileupload"},
                    files={"fileToUpload": (yuklangan_rasm.name, yuklangan_rasm.getvalue())}
                )
                
                if javob.status_code == 200 and javob.text.startswith("https://"):
                    tayyor_link = javob.text.strip()
                    st.success("Tayyor! Quyidagi havolani nusxalab oling:")
                    st.code(tayyor_link)
                    st.markdown(f"[Havolani brauzerda ochib ko'rish]({tayyor_link})")
                else:
                    st.error("Rasmni yuklashda xatolik yuz berdi. Qayta urinib ko'ring.")
            except Exception as e:
                st.error(f"Internet bilan bog'lanishda xatolik: {e}")
