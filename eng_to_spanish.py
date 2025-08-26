import getpass
import os
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

continue_game = True

def setup_env():
    # Load environment variables from .env if available (optional)
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except Exception:
        pass

    # --- LangSmith (optional) ---
    # If you use LangSmith, enable tracing. Otherwise, you can omit these.
    os.environ.setdefault("LANGSMITH_TRACING", "true")
    if "LANGCHAIN_API_KEY" not in os.environ:
        val = getpass.getpass(prompt="Enter your LangSmith API key (optional): ")
        if val:
            os.environ["LANGCHAIN_API_KEY"] = val

    if "LANGCHAIN_PROJECT" not in os.environ:
        val = getpass.getpass(prompt='Enter your LangSmith Project Name (default="default"): ')
        os.environ["LANGCHAIN_PROJECT"] = val or "default"

    # --- OpenAI API key (required) ---
    if not os.environ.get("OPENAI_API_KEY"):
        os.environ["OPENAI_API_KEY"] = getpass.getpass("Enter API key for OpenAI: ")

def english_to_spanish(chat_model, english_message):
    messages = [
        SystemMessage(content="Translate the following from English into Spanish."),
        HumanMessage(content=english_message),
    ]
    # Invoke and print the response content
    response = chat_model.invoke(messages)

    return response.content

def generate_english_message(chat_model):
    messages = [
        SystemMessage(content="Generate a random short and simple English message which is different from the previous ones.")
    ]
    # Invoke and print the response content
    response = chat_model.invoke(messages)

    return response.content

def main():
    setup_env()

    # Initialize the chat model
    return ChatOpenAI(model="gpt-4o-mini")


if __name__ == "__main__" and continue_game:
    print("Running chat_model.py...")
    print("---" * 20)
    print("Translate the followig from English into Spanish.")
    llm = main()

    while continue_game:
        random_english_message = generate_english_message(llm)
        print(random_english_message)
        human_spanish_message = input("Translate the above message into Spanish: ")
        llm_spanish_message = english_to_spanish(llm, random_english_message)
        print(f"The correct translation is:{llm_spanish_message}")
        #print(compare_spanish_messages(llm, human_spanish_message, llm_spanish_message))
        print("---" * 20)
        continue_game = input("Continue? (y/n): ").capitalize() == "Y"
        print("---" * 20)
