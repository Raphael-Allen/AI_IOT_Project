import json
from ai_brain import AIBrain
from smart_home import SmartHomeController

class Agent:
    def __init__(self):
        self.brain = AIBrain()
        self.home = SmartHomeController()
        self.history = []
        print("Agent Ready")

    def build_messages(self, user_message):
        status = json.dumps(self.home.get_status(), indent=2)
        system_message = {
        "role": "user",
        "content": f"""You are a smart home controller. Reply with ONLY a JSON object, nothing else.

Device status: {status}

JSON format: {{"target": "lights", "action": "on", "params": {{}}}}
Targets: lights, fan, heater, all
Actions:
- lights: on, off, dim (params: {{"brightness": 50}})
- fan: on, off, speed (params: {{"speed": 3}})
- heater: on, off, set (params: {{"temperature": 24}})
- all: off"""
        }
        messages = [system_message] + self.history + [{"role": "user", "content": user_message}]
        return messages
    
    def handle_response(self, response):
        response = response.strip()
        try:
            action = json.loads(response)
            result = self.home.execute_action(
                action["target"],
                action["action"],
                action.get("params", {})
            )
            return result
        except json.JSONDecodeError:
            return response
    def run(self):
        print("Smart Home Agent running. Type 'quit' to exit.\n")
        while True:
            user_input = input("You: ").strip()
            if not user_input:
                continue
            if user_input.lower() == "quit":
                print("Goodbye")
                break
            messages = self.build_messages(user_input)
            response = self.brain.chat(messages)
            result = self.handle_response(response)
            self.history.append({"role": "user", "content": user_input})
            self.history.append({"role": "assistant", "content": response})
            print(f"Agent: {result}\n")

if __name__ == "__main__":
    agent = Agent()
    agent.run()
