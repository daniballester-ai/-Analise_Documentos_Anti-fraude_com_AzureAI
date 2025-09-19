from fileinput import filename
import streamlit as st
from services.blob_service import upload_blob

from services.credit_card_service import analize_credi_card

def configure_interface():
    st.set_page_config(page_title="DIO - Anti Fraude", page_icon=":credit_card:", layout="wide")
    st.title("🤖 DIO - Upload de Arquivos Anti Fraude com Azure")
    st.sidebar.title("Navegação")
    st.sidebar.markdown("---")
    uploaded_file = st.file_uploader("Carregue um arquivo", type=["png", "jpg", "jpeg"])

    if uploaded_file is not None:
        filename = uploaded_file.name
        #enviar para o blob do azure
        blob_url = upload_blob(uploaded_file, filename)
        if blob_url:
            st.write(f"Arquivo {filename} enviado com sucesso para {blob_url}")
            credit_card_info = analize_credi_card(blob_url)
            show_image_and_validation(blob_url, credit_card_info)
        else:
            st.write(f"Erro ao enviar arquivo {filename}")    

def show_image_and_validation(blob_url, credit_card_info):
    st.image(blob_url, caption="Imagem Enviada", use_column_width=True)
    st.write("Resultado da validação:")
    if credit_card_info and credit_card_info["card_name"]:
        st.markdown(f"<h1 style='color: green;'>Cartão válido</h1>", unsafe_allow_html=True)
        st.write(f"Cartão de crédito: {credit_card_info['card_name']}")
        st.write(f"Número do Cartão: {credit_card_info['number']}")
        st.write(f"Nome do Titular: {credit_card_info['card_holder_name']}")
        st.write(f"Data de Expiração: {credit_card_info['expiration_date']}")
    else:
        st.markdown(f"<h1 style='color: red;'>Cartão inválido</h1>", unsafe_allow_html=True)
        st.write("Esse não é um cartão de crédito válido")

if __name__ == "__main__":
    configure_interface()