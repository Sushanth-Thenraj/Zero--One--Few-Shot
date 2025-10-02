import os
from google.ai import generativelanguage as gl

# Set your Gemini API key here
os.environ["GOOGLE_API_KEY"] = "YOUR_GEMINI_API_KEY"

# Initialize the client
client = gl.TextServiceClient()

def generate_response(prompt, temperature=0.3):
    """Generates text using Gemini 2.0 (text-bison-001)"""
    try:
        response = client.generate_text(
            model="models/text-bison-001",
            prompt=prompt,
            temperature=temperature
        )
        return response.result
    except Exception as e:
        print(f"Error generating response: {e}")
        return "I'm sorry, I couldn't process your request at the moment."

def run_activity():
    print("/// Zero-Shot, One-Shot, Few-Shot Learning with Gemini 2.0 ///\n")

    category = input("Enter the category (e.g., animals, countries, fruits): ")
    item = input(f"Enter a specific {category} to classify: ")

    # --- Zero-Shot Learning ---
    print("/// Zero-Shot Learning ///")
    zero_shot_prompt = f"Is {item} a {category}? Answer with 'Yes' or 'No'."
    print(f"Prompt: {zero_shot_prompt}")
    print(f"Response: {generate_response(zero_shot_prompt)}\n")

    # --- One-Shot Learning ---
    print("/// One-Shot Learning ///")
    one_shot_prompt = f"""Determine if {item} is a {category}.
Here is an example:
Example: Is apple a fruit? Yes.
Now you try:
Example: Is {item} a {category}?
Answer:"""
    print(f"Prompt: {one_shot_prompt}")
    print(f"Response: {generate_response(one_shot_prompt)}\n")

    # --- Few-Shot Learning ---
    print("/// Few-Shot Learning ///")
    few_shot_prompt = f"""Determine if {item} is a {category}. Here are some examples:
Example 1: Is dog an animal? Yes.
Example 2: Is car a fruit? No.
Now you try:
Example: Is {item} a {category}?
Answer:"""
    print(f"Prompt: {few_shot_prompt}")
    print(f"Response: {generate_response(few_shot_prompt)}\n")

    # --- Creative Few-Shot Example ---
    print("/// Creative Few-Shot Example ///")
    creative_few_shot_prompt = f"""Write one sentence on the given word. Here are some examples:
Example 1: Word: Happiness. Sentence: Happiness is a warm hug on a cold day.
Example 2: Word: Adventure. Sentence: Adventure awaits those who dare to explore the unknown.
Now you try:
Word: {item}. Sentence:"""
    print(f"Prompt: {creative_few_shot_prompt}")
    print(f"Response: {generate_response(creative_few_shot_prompt, temperature=0.7)}\n")

    # --- Reflection Questions ---
    print("/// Reflection Questions ///")
    print("How did the model's responses differ across zero-shot, one-shot, and few-shot learning?")
    print("Which approach provided the most accurate or creative responses and why?")
    print("How did the examples in few-shot learning influence the model's output?\n")

if __name__ == "__main__":
    run_activity()

