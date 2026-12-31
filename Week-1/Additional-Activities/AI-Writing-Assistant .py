
import os
from google import genai

# Initialize Gemini API
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("Error: Please set your GEMINI_API_KEY.")
    raise SystemExit

client = genai.Client(api_key=API_KEY)

# Generate AI content
def generate_content(task, user_input, temperature):

    prompt = f"""
    You are an AI Writing Assistant.

    Task: {task}

    User Request: {user_input}

    Follow the requested task carefully.
    Use clear, useful and appropriate language.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "temperature": temperature
        }
    )

    return response.text


# Main application
def main():

    print("\n===== AI WRITING ASSISTANT =====")

    print("\nChoose your task:")
    print("1. Blog Writing")
    print("2. Email Drafting")
    print("3. Code Explanation")
    print("4. Social Media Post")

    choice = input("\nEnter your choice (1-4): ")

    tasks = {
        "1": "Write a blog post",
        "2": "Draft a professional email",
        "3": "Explain the given programming code",
        "4": "Create an engaging social media post"
    }

    if choice not in tasks:
        print("Invalid choice. Please try again.")
        return

    user_input = input("\nEnter your topic, request or code: ")

    if not user_input.strip():
        print("Input cannot be empty.")
        return

    print("\nChoose creativity level:")
    print("1. Low creativity")
    print("2. Medium creativity")
    print("3. High creativity")

    level = input("Enter your choice (1-3): ")

    temperatures = {
        "1": 0.2,
        "2": 0.7,
        "3": 1.0
    }

    if level not in temperatures:
        print("Invalid creativity choice.")
        return

    temperature = temperatures[level]

    try:
        print("\nGenerating your content...")

        result = generate_content(
            tasks[choice],
            user_input,
            temperature
        )

        print("\n===== GENERATED OUTPUT =====\n")
        print(result)

        print("\nChoose output format:")
        print("1. Save as TXT")
        print("2. Save as Markdown")
        print("3. Display only")

        output_choice = input("Enter your choice (1-3): ")

        if output_choice == "1":
            filename = "AI_Output.txt"
        elif output_choice == "2":
            filename = "AI_Output.md"
        else:
            print("Output displayed successfully!")
            return

        with open(filename, "w", encoding="utf-8") as file:
            file.write(result)

        print(f"Output saved successfully as {filename}")

    except Exception as error:
        print("Something went wrong:", error)


if __name__ == "__main__":
    main()
