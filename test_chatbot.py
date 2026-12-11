from transformers import pipeline

# Load the model
chatbot = pipeline("text-generation", model="distilgpt2")

# Test prompts
test_prompts = [
    "Hello, how are you?",
    "What is artificial intelligence?",
    "Tell me about machine learning",
    "How do I write Python code?",
    "What is the meaning of life?"
]

print("Testing Chatbot with Different Prompts")
print("=" * 50)

for i, prompt in enumerate(test_prompts, 1):
    print(f"\nTest {i}: {prompt}")
    print("-" * 30)
    try:
        response = chatbot(prompt, max_length=60)
        print(f"Response: {response[0]['generated_text']}")
    except Exception as e:
        print(f"Error: {e}")
    print("-" * 30)