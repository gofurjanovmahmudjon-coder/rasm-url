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
                manzil = "https://catbox.moe" + "/user/api.php"
                javob = requests.post(
                    manzil,
                    data={"reqtype": "fileupload"},
                    files={"fileToUpload": ("rasm.jpg", yuklangan_rasm.getvalue(), yuklangan_rasm.type)}
                )
                
                if javob.status_code == 200 and javob.text.startswith("https://"):
                    tayyor_link = javob.text.strip()
                    st.success("Tayyor! Quyidagi havolani nusxalab oling:")
                    st.code(tayyor_link)
                    st.markdown(f"[Havolani brauzerda ochib ko'rish]({tayyor_link})")
                else:
                    st.error(f"Server javobi ({javob.status_code}): {javob.text}")
            except Exception as e:
                st.error(f"Internet bilan bog'lanishda xatolik: {e}")

