import cohere


co = cohere.ClientV2(api_key="YOUR_COHERE_API_KEY")

print("Welcome! Type your message to chat with the AI.")

while True:
    user_prompt = input("\nYou: ")
    
    # Get response from the latest Cohere model
    response = co.chat(
        model="command-a-03-2025",
        messages=[{"role": "user", "content": user_prompt}]
    )
    
    # Extract and print the generated text
    ai_response = response.message.content[0].text
    print(f"AI: {ai_response}")