import os
import streamlit as st
from azure.storage.blob import BlobServiceClient
from utils.config import Config

def upload_blob(file, file_name):
    try:
        blob_service_client = BlobServiceClient.from_connection_string(Config.AZURE_STORAGE_CONNECTION_STRING)
        blob_client = blob_service_client.get_blob_client(container=Config.CONTAINER_NAME, blob=file_name)
        blob_client.upload_blob(file, overwrite=True)
        return f"https://{blob_service_client.account_name}.blob.core.windows.net/{Config.CONTAINER_NAME}/{file_name}"
    except Exception as e:
        st.error(f"Erro ao fazer upload do arquivo {file_name} para o blob storage: {e}")
        return None
