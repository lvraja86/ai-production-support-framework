from transformers import pipeline

# Load the distilGPT2 model for text generation
chatbot = pipeline("text-generation", model="distilgpt2")

print("Mini Chatbot (distilGPT2)")
print("Type 'quit' or 'exit' to stop")
print("-" * 40)

while True:
    # Get user input
    user_input = input("You: ")
    
    # Check if user wants to quit
    if user_input.lower() in ['quit', 'exit']:
        print("Goodbye!")
        break
    
    # Generate response with proper parameters
    try:
        response = chatbot(
            user_input,
            max_new_tokens=150,  # Increased length for better responses
            temperature=0.8,     # Higher temperature for more creativity
            do_sample=True,      # Enable sampling
            top_p=0.95,         # Higher top_p for more diversity
            repetition_penalty=1.2,  # Reduce repetition
            pad_token_id=50256,
            clean_up_tokenization_spaces=False,
            num_return_sequences=1
        )
        # Extract only the generated part (remove the input)
        generated_text = response[0]['generated_text']
        if generated_text.startswith(user_input):
            generated_text = generated_text[len(user_input):].strip()
        
        print(f"Bot: {generated_text}")
        print("-" * 40)
    except Exception as e:
        print(f"Error: {e}")
        print("-" * 40)