import os
import glob
from dotenv import load_dotenv

# Import namespaces
# >>> PASTE CODE BLOCK 1 HERE <<<



# The folder that contains this file (so the app finds .env and the brochures from any folder)
APP_FOLDER = os.path.dirname(os.path.abspath(__file__))


def check_settings(endpoint, deployment):
    """Returns a clear message if the .env file is not filled in correctly."""
    if not endpoint or endpoint.startswith("your_"):
        return "Open the .env file and paste your Azure OpenAI Endpoint into AZURE_OPENAI_ENDPOINT. Then save the file."
    if "/api/projects/" in endpoint:
        return "This is the PROJECT endpoint. Copy the Azure OpenAI Endpoint from the Foundry Home page instead."
    if not deployment or deployment.startswith("your_"):
        return "Open the .env file and type your model deployment name (for example gpt-5.2) into MODEL_DEPLOYMENT. Then save the file."
    return None


def explain_error(ex):
    """Turns common errors into a plain-English hint."""
    name = type(ex).__name__
    details = str(ex)
    if name in ("CredentialUnavailableError", "ClientAuthenticationError"):
        hint = "Azure sign-in problem. Run  az login  in this terminal, then run the app again."
    elif name == "NotFoundError":
        hint = "Not found. Check that MODEL_DEPLOYMENT in .env is exactly your deployment name, and that AZURE_OPENAI_ENDPOINT is the Azure OpenAI Endpoint."
    elif name in ("AuthenticationError", "PermissionDeniedError"):
        hint = "Access denied. Sign in with  az login  using the same account you used in the Foundry portal."
    elif name == "APIConnectionError":
        hint = "Can't reach the endpoint. Check AZURE_OPENAI_ENDPOINT in .env and your internet connection."
    elif name == "NameError":
        hint = "A code block is missing. Check that you pasted all 4 code blocks."
    else:
        hint = "Something went wrong."
    return f"{hint}\nDetails: {details}"


def main():
    # Clear the console
    os.system('cls' if os.name == 'nt' else 'clear')

    openai_client = None
    vector_store = None

    try:
        # Get configuration settings
        load_dotenv(os.path.join(APP_FOLDER, ".env"))
        azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT", "").strip()
        model_deployment = os.getenv("MODEL_DEPLOYMENT", "").strip()
        problem = check_settings(azure_openai_endpoint, model_deployment)
        if problem:
            print(problem)
            return

        # Initialize the OpenAI client
        # >>> PASTE CODE BLOCK 2 HERE <<<

        # Create vector store and upload files
        # >>> PASTE CODE BLOCK 3 HERE <<<

        # Track conversation state
        last_response_id = None

        # Loop until the user wants to quit
        while True:
            input_text = input('\nEnter a question (or type "quit" to exit): ')
            if input_text.lower() == "quit":
                break
            if len(input_text) == 0:
                print("Please enter a question.")
                continue

            # Get a response using tools
            # >>> PASTE CODE BLOCK 4 HERE <<<

    except Exception as ex:
        print(explain_error(ex))

    finally:
        # Clean up: delete this run's vector store and uploaded brochures, so nothing is left behind
        if openai_client and vector_store:
            try:
                for vs_file in openai_client.vector_stores.files.list(vector_store_id=vector_store.id):
                    openai_client.files.delete(vs_file.id)
                openai_client.vector_stores.delete(vector_store.id)
                print("\nCleaned up: vector store and uploaded brochures deleted.")
            except Exception as ex:
                print(f"\nCould not clean up the vector store: {ex}")


if __name__ == '__main__':
    main()
