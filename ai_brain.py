from ollama import Client

class AIBrain:
    def __init__(self, model_name="llama3.2"):
        self.model_name = model_name
        self.client = Client(host="http://localhost:11434")
        print(f"AI Brain ready - using model: {self.model_name}")

    def query(self, prompt):
        result = self.client.generate(model=self.model_name, prompt=prompt)
        return result['response']
    
    def chat(self, messages):
        result = self.client.chat(model=self.model_name, messages=messages)
        return result['message']['content']
    
if __name__ == "__main__":
    brain = AIBrain()
    response = brain.query("Say hello.")
    print(response)