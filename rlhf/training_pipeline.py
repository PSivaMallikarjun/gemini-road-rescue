from rlhf.feedback_collector import fetch_feedback
from rlhf.reward_model import train_reward_model

def run_training():
    data = fetch_feedback()
    model = train_reward_model(data)
    # stub: save model to GCS or Vertex
    model.save_pretrained("gs://{}/rlhf_reward_model".format(os.getenv("GOOGLE_CLOUD_STORAGE_BUCKET")))
