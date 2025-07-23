from .vision_process import extract_insights
from .document_ai import extract_structured_data

def extract_labels_and_data(uri: str):
    """
    Decide by extension whether to call vision or doc AI,
    and unify results under 'labels' and 'data'.
    """
    if uri.endswith((".jpg", ".png")):
        return extract_insights(uri)
    if uri.endswith(".pdf"):
        return extract_structured_data(uri)
    raise ValueError("Unsupported URI type for label_extract")
