from azure.core.credential import AzureKeyCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeResult
from utils.config import Config

def analize_credi_card(card_url):
    try:
        credential = AzureKeyCredential(Config.SUBSCRIPTION_KEY)
        document_Client = DocumentIntelligenceClient(Config.ENDPOINT,credential)

        card_info = document_Client.begin_analyze_document("prebuilt-creditCard", AnalyzeDocumentRequest(url_source=card_url))
        result = card_info.result()

        for document in result.documents:
            fields = document.get('fields', {})
            return {
                'card_name': fields.get('card_name', None),
                'number': fields.get('number', None),
                'card_holder_name': fields.get('card_holder_name', None),
                'expiration_date': fields.get('expiration_date', None),
            }

        return result
    except Exception as e:
        return None
