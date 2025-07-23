from sub_agents import AssistantAgent, UserProxyAgent
from utils.vision_processor import analyze_damage_level
from utils.prompt_templates import DAMAGE_ASSESS_PROMPT

class VehicleDamageAssessor:
    def __init__(self, llm_config=None):
        self.assistant = AssistantAgent(
            name="DamageAssessorAgent",
            llm_config=llm_config or {"temperature": 0.3},
        )
        self.user_proxy = UserProxyAgent(
            name="VehicleUser",
            human_input_mode="NEVER",
            max_consecutive_auto_reply=3
        )

    def assess_damage(self, image_path):
        # Use a computer vision utility to extract basic insights
        damage_level = analyze_damage_level(image_path)
        
        # Prepare the dynamic prompt
        prompt = DAMAGE_ASSSESS_PROMPT.format(damage_level=damage_level)
        
        # Initiate LLM agent conversation
        self.user_proxy.initiate_chat(self.assistant, message=prompt)

        return self.user_proxy.last_message()

# Example usage
if __name__ == "__main__":
    assessor = VehicleDamageAssessor()
    result = assessor.assess_damage("input_images/car_crash_001.jpg")
    print("LLM-based Assessment:", result)
