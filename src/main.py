import sys
from src.config import Config
from src.providers import get_chat_provider

def start_app():
    try:
        # Dynamically fetch the configured active engine 
        llm_engine = get_chat_provider()
        llm_engine.initialize_chat()
    except NotImplementedError as nie:
        print(f"\n[Feature Status]: {nie}")
        sys.exit(0)
    except Exception as e:
        print(f"\n[Initialization Critical Failure]: {e}")
        sys.exit(1)

    print("====================================================")
    print(f" Multi-LLM Modular Engine Operational")
    print(f" Connected Platform: {llm_engine.model_name}")
    print(" Type 'quit' or 'exit' to terminate.")
    print("====================================================\n")

    while True:
        try:
            user_prompt = input("\nYou: ").strip()
            
            if not user_prompt:
                continue
            if user_prompt.lower() in ['quit', 'exit']:
                print("\nShutting down session. Goodbye!")
                break
                
            print(f"AI Engine thinking...", end="\r")
            
            # This calls whichever provider is currently set in your config
            reply = llm_engine.send_message(user_prompt)
            
            print(" " * 30, end="\r")  # Clear line
            print(f"AI: {reply}")
            
        except KeyboardInterrupt:
            print("\n\nSession terminated by keyboard interrupt.")
            break
        except Exception as e:
            print(f"\n[Runtime Exception occurred]: {str(e)}")

if __name__ == "__main__":
    start_app()