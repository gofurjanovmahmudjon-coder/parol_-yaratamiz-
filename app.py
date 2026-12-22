import random
import streamlit as st

st.title("🔐 Shaxsiy Parol Yaratuvchi")
st.write("Ma'lumotlaringizni kiriting, men eslab qolishga oson va xavfsiz parollar tuzib beraman.")

# Foydalanuvchi ma'lumotlarini kiritish kataklari
ism = st.text_input("Ismingiz (masalan, Mahmudjon):")
familiya = st.text_input("Familiyangiz (masalan, Gofurjanov):")
yil = st.text_input("Tug'ilgan yilingiz (masalan, 2010):")
raqam = st.text_input("Sevimli raqamingiz (masalan, 7 yoki 77):")

if st.button("Parollarni yaratish"):
    if ism and familiya and yil and raqam:
        ism_toza = ism.strip().capitalize()
        fam_toza = familiya.strip().capitalize()
        yil_toza = yil.strip()
        raqam_toza = raqam.strip()
        
        belgilar = ["!", "@", "#", "$", "&", "*"]
        b1 = random.choice(belgilar)
        b2 = random.choice(belgilar)
        
        # Sevimli raqam qo'shilgan 3 xil parol
        variant_1 = f"{ism_toza}{raqam_toza}{b1}"
        variant_2 = f"{ism_toza[:3]}{fam_toza[:3]}{yil_toza[-2:]}_{raqam_toza}{b1}"
        variant_3 = f"{fam_toza}{b1}{yil_toza}{b2}{raqam_toza}"
        
        st.success("Siz uchun 3 xil tayyor parol:")
        
        st.write("**1-variant (Sodda va oson):**")
        st.code(variant_1)
        
        st.write("**2-variant (O'rtacha murakkab):**")
        st.code(variant_2)
        
        st.write("**3-variant (Kuchliroq):**")
        st.code(variant_3)
    else:
        st.warning("Iltimos, avval barcha 4 ta katakni to'ldiring!")
