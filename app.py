import streamlit as st
from cipher import caesar_cipher, vigenere_cipher

st.title("🔐 Aplikasi Kriptografi Sederhana")
st.write("Pilih algoritma, masukkan pesan dan kunci untuk mengenkripsi atau mendekripsi.")

algo = st.selectbox("Pilih Algoritma", ["Caesar Cipher", "Vigenere Cipher"])
mode = st.radio("Pilih Mode", ["Enkripsi", "Dekripsi"])
text = st.text_area("Masukkan Pesan")
key = st.text_input("Masukkan Kunci (angka untuk Caesar, teks untuk Vigenere)")

if st.button("Proses"):
    if algo == "Caesar Cipher":
        if not key.isdigit():
            st.error("Kunci harus berupa angka untuk Caesar Cipher.")
        else:
            result = caesar_cipher(text, int(key), mode.lower())
            st.success(f"Hasil {mode}: {result}")
    else:
        if not key.isalpha():
            st.error("Kunci harus berupa huruf untuk Vigenere Cipher.")
        else:
            result = vigenere_cipher(text, key, mode.lower())
            st.success(f"Hasil {mode}: {result}")
