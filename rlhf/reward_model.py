from transformers import AutoModelForSequenceClassification

def train_reward_model(feedback_data):
    texts = [f["feedback"] for f in feedback_data]
    labels = [f["rating"] for f in feedback_data]
    # stub: Use a simple pretrained model
    model = AutoModelForSequenceClassification.from_pretrained("bert-base-uncased", num_labels=5)
    # ... preprocess and train ...
    return model
