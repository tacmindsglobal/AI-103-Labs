---
lab:
  title: Create a generative AI app that uses tools
  description: Learn how to use tools to extend the capabilities of a model.
  level: 300
  duration: 30
---

# Create a generative AI app that uses tools

In this exercise, you'll use the Microsoft Foundry portal and the Responses API to build an AI chat application. Then you'll integrate knowledge into your application by using the *web_search* and *file_search* tools.

This exercise takes approximately **30** minutes.

> **Important (hosted labs such as Skillable or XtremeLabs)**: Open this page in the web browser **inside the lab virtual machine**, and copy and paste the code there. Don't use the lab's **Type** button, and don't paste code from your own computer into the lab machine: both type the code letter by letter, and Visual Studio Code then changes the spaces at the start of the lines, which breaks Python code.

> **Note**: Some of the technologies used in this exercise are in preview or in active development. You may experience some unexpected behavior, warnings, or errors.

## Prerequisites

Before starting this exercise, ensure you have:

- An active [Azure subscription](https://azure.microsoft.com/pricing/purchase-options/azure-account)
- [Visual Studio Code](https://code.visualstudio.com/) installed
- [Python version **3.13.xx**](https://www.python.org/downloads/release/python-31312/) installed\*
- [Git](https://git-scm.com/install/) installed and configured
- [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?view=azure-cli-latest) installed

> \* Python 3.14 is available, but some dependencies are not yet compiled for that release. Use Python 3.13.

# Create a Microsoft Foundry project

Microsoft Foundry uses projects to organize models, resources, data, and other assets used to develop an AI solution.

1. In a web browser, open the [Microsoft Foundry portal](https://ai.azure.com) at `https://ai.azure.com` to start building; signing in using your Azure credentials. Close any tips or quick start panes that are opened the first time you sign in.

1. If it is not already enabled, in the tool bar at the top of the page, enable the **New Foundry** option. Then, if prompted, create a new project with a unique name; expanding the **Advanced options** area to specify the following settings for your project:
    - **Foundry resource**: *Use the default name for your resource (usually {project_name}-resource)*
    - **Subscription**: *Your Azure subscription*
    - **Resource group**: *Create or select a resource group*
    - **Region**: Select any of the **AI Foundry recommended** regions in **[this list](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#region-availability)**

    > **Hosted labs**: When you create the project, make sure the **Set up recommended resources** option is **not** selected (untick it), so that you create each resource yourself by following these steps.

1. Wait for your project to be created. Then view its home page.

## Deploy a model

Next, let's deploy a model that you'll use in your chat application.

1. Now you're ready to explore models. On the **Discover** page, select the **Models** tab to view the Microsoft Foundry model catalog.
1. In the model catalog, search for `gpt-5.2`.
1. Review the model card, and then deploy it using the default settings.

    > **Hosted labs**: Before you deploy, make sure the deployment name is exactly `gpt-5.2`. The lab environment may deny other names.
1. When the model has been deployed, it will open in the model playground.

## Experiment with tools in the playground

Before developing a chat application, let's explore how the model responds in the playground. This will help you understand why grounding data matters.

1. After deploying your model, you should be in the playground with that model selected. If not, select **Build** in the top menu bar, then select **Deployments** on the left, and then select the model you deployed.
1. In the model playground, in the pane on the left, ensure that your **gpt-5.2** model is selected.

1. In the **Instructions** field, enter the following prompt:

    ```
    You are a travel assistant that provides information on travel services available from Margie's Travel.
    ```

1. In the chat pane, enter the query `What are some recommended tourist activities in New York next month?` and review the response.

    The response should be fairly generic — the model provides general knowledge based on its training data, but doesn't have access to current information about what's happening in New York next month.

1. In the pane on the left, under the instructions, in the **Tools** section, select **Add** and add the **web_search** tool.

1. In the chat pane, enter the same query `What are some recommended tourist activities in New York next month?` and review the response.

    This time, the model uses the *web_search* tool to find current information about activities in New York.

## Create an app that uses tools

Now that you've seen how tools can extend a model's capabilities in the playground, let's build a client application that uses tools to provide travel advice for Margie's Travel customers.

# Get the endpoint

You'll need an endpoint to connect to the model from a client application. In this exercise, we're going to use the OpenAI SDK to chat with the model; and we'll use the Azure OpenAI endpoint with Entra ID authentication to connect to it.

> **Note**: As an alternative to Entra ID authentication, you could use the API Key for the project. Using Entra ID authentication is preferred whenever possible.

1. On the menu bar, select the **Home** page.
1. Note the **Azure OpenAI Endpoint** displayed there.

    > **Tip**: You'll use the **Azure OpenAI Endpoint** in this exercise, <u>not</u> the project endpoint!

### Get the application files from GitHub

The initial application files you'll need to develop your chat application are provided in a GitHub repo.

1. Open Visual Studio Code.
1. Open the command palette (*Ctrl+Shift+P*) and use the `Git:clone` command to clone the `https://github.com/tacmindsglobal/AI-103-Labs` repo to a local folder (it doesn't matter which one). Then open it.

    You may be prompted to confirm you trust the authors.

### Prepare the application configuration

1. In Visual Studio Code, view the **Extensions** pane; and if it is not already installed, install the **Python** extension.
1. In the **Command Palette**, use the command `python:select interpreter`. Then select an existing environment if you have one, or create a new **Venv** environment based on your Python 3.13 installation.

    > **Tip**: If you are prompted to install dependencies, you can install the ones in the *requirements.txt* file in the */labfiles/tools/python/tools-app* folder; but it's OK if you don't - we'll install them later!

1. In the Explorer pane, navigate to the folder containing the application code files at **/labfiles/tools/python/tools-app**. The application files include:
    - **brochures** (a folder containing Margie's Travel brochures)
    - **.env** (the application configuration file)
    - **requirements.txt** (the Python package dependencies that need to be installed)
    - **tools-app.py** (the code file for the application)
    - **tools-app-complete.py** (the finished code, if you get stuck)

1. In the **Explorer** pane, right-click the **tools-app** folder containing the application files, and select **Open in integrated terminal** (or open a terminal in the **Terminal** menu and navigate to the */labfiles/tools/python/tools-app* folder.)

    > **Note**: Opening the terminal in Visual Studio Code will automatically activate the Python environment. You may need to enable running scripts on your system.

1. Ensure that the terminal is open in the **/labfiles/tools/python/tools-app** folder with the prefix **(.venv)** to indicate that the Python environment you created is active.
1. Install the OpenAI SDK, Azure identity, and other required packages by running the following command:

    ```
    pip install -r requirements.txt
    ```

1. In the **Explorer** pane, in the **/labfiles/tools/python/tools-app** folder, select the **.env** file to open it. Then update the configuration values to include the **Azure OpenAI Endpoint** and the name assigned to the deployment for the **gpt-5.2** model.

    > **Tip**: Copy the **Azure OpenAI Endpoint** (not the project endpoint!) from the project home page in the Foundry portal, and enter the exact deployment name assigned to your deployment in the `MODEL_DEPLOYMENT` setting.

    Save the modified configuration file.

### Write code to implement chat with tools

1. In the **Explorer** pane, in the **/labfiles/tools/python/tools-app** folder, select the **tools-app.py** file to open it.
1. Review the existing code. You will add code to use the OpenAI SDK to access your model.

    > **How to paste each code block (so the spaces are always right)**: in **tools-app.py**, find the line `# >>> PASTE CODE BLOCK n HERE <<<` for that block. **Triple-click** the line to select the whole line, then paste (*Ctrl+V*). Each code block already has the right spaces at the start of every line for its place in the file, so don't add or remove any spaces.

1. At the top of the code file, under the existing namespace references, find the comment **Import namespaces**. Replace the line `# >>> PASTE CODE BLOCK 1 HERE <<<` with the following code to import the namespaces you will need to use the OpenAI SDK:

    **Code block 1**

    ```python
    from openai import OpenAI
    from azure.identity import DefaultAzureCredential, get_bearer_token_provider
    ```

1. In the **main** function, note that code to load the endpoint and model deployment name from the configuration file has already been provided. It also checks your **.env** values and tells you what to fix if one is missing or if you used the project endpoint. Then find the comment **Initialize the OpenAI client**, and replace the line `# >>> PASTE CODE BLOCK 2 HERE <<<` with the following code to create a client for the OpenAI API:

    **Code block 2**

    ```python
            token_provider = get_bearer_token_provider(
                DefaultAzureCredential(), "https://ai.azure.com/.default"
            )
            openai_client = OpenAI(
                base_url=azure_openai_endpoint,
                api_key=token_provider
            )
    ```

1. In the **main** function, find the comment **Create vector store and upload files**, and replace the line `# >>> PASTE CODE BLOCK 3 HERE <<<` with the following code:

    **Code block 3**

    ```python
            pdf_files = glob.glob(os.path.join(APP_FOLDER, "brochures", "*.pdf"))
            if not pdf_files:
                print("No PDF files found in the brochures folder!")
                return
            print("Creating vector store and uploading files...")
            vector_store = openai_client.vector_stores.create(
                name="travel-brochures"
            )
            file_streams = [open(f, "rb") for f in pdf_files]
            try:
                file_batch = openai_client.vector_stores.file_batches.upload_and_poll(
                    vector_store_id=vector_store.id,
                    files=file_streams
                )
            finally:
                for f in file_streams:
                    f.close()
            print(f"Vector store created with {file_batch.file_counts.completed} files.")
    ```

    This code finds the brochures, creates a vector store for your model, and uploads the brochures to it. We'll use this vector store with the *file_search* tool.

1. In the **main** function, note that code to request a user prompt until the user quits the app has been provided. Within this loop, find the **Get a response using tools** comment, and replace the line `# >>> PASTE CODE BLOCK 4 HERE <<<` with the following code:

    **Code block 4**

    ```python
                response = openai_client.responses.create(
                    model=model_deployment,
                    instructions="""
                    You are a travel assistant that provides information on travel services available from Margie's Travel.
                    Answer questions about services offered by Margie's Travel using the provided travel brochures.
                    Search the web for general information about destinations or current travel advice.
                    """,
                    input=input_text,
                    previous_response_id=last_response_id,
                    tools=[
                        {
                            "type": "file_search",
                            "vector_store_ids": [vector_store.id]
                        },
                        {
                            "type": "web_search"
                        }
                    ]
                )
                print(response.output_text)
                last_response_id = response.id
    ```

    This code submits a prompt and specifies that the *file_search* tool can be used to search the vector store and the *web_search* tool can be used for general web searches.

    > **Note**: When you quit the app, the code that's already provided at the end of the **main** function deletes the vector store and the uploaded brochures, so nothing is left behind in your project.

    <details>
    <summary><b>Prefer to copy the final code?</b> Select here to see the complete tools-app.py</summary>

    In **tools-app.py**, press *Ctrl+A* to select all the existing code, then paste the following code to replace it.

    > **Copy and paste not working?** You don't need to copy anything: the same finished code is already in the folder as **tools-app-complete.py**. In the steps below, run `python tools-app-complete.py` instead of `python tools-app.py`.

    ```python
    import os
    import glob
    from dotenv import load_dotenv

    # Import namespaces
    from openai import OpenAI
    from azure.identity import DefaultAzureCredential, get_bearer_token_provider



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
            token_provider = get_bearer_token_provider(
                DefaultAzureCredential(), "https://ai.azure.com/.default"
            )
            openai_client = OpenAI(
                base_url=azure_openai_endpoint,
                api_key=token_provider
            )

            # Create vector store and upload files
            pdf_files = glob.glob(os.path.join(APP_FOLDER, "brochures", "*.pdf"))
            if not pdf_files:
                print("No PDF files found in the brochures folder!")
                return
            print("Creating vector store and uploading files...")
            vector_store = openai_client.vector_stores.create(
                name="travel-brochures"
            )
            file_streams = [open(f, "rb") for f in pdf_files]
            try:
                file_batch = openai_client.vector_stores.file_batches.upload_and_poll(
                    vector_store_id=vector_store.id,
                    files=file_streams
                )
            finally:
                for f in file_streams:
                    f.close()
            print(f"Vector store created with {file_batch.file_counts.completed} files.")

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
                response = openai_client.responses.create(
                    model=model_deployment,
                    instructions="""
                    You are a travel assistant that provides information on travel services available from Margie's Travel.
                    Answer questions about services offered by Margie's Travel using the provided travel brochures.
                    Search the web for general information about destinations or current travel advice.
                    """,
                    input=input_text,
                    previous_response_id=last_response_id,
                    tools=[
                        {
                            "type": "file_search",
                            "vector_store_ids": [vector_store.id]
                        },
                        {
                            "type": "web_search"
                        }
                    ]
                )
                print(response.output_text)
                last_response_id = response.id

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
    ```

    </details>

1. Save the changes to the code file. Then, in the terminal pane, use the following command to sign into Azure.

    ```powershell
    az login
    ```

    > **Note**: In most scenarios, just using *az login* will be sufficient. However, if you have subscriptions in multiple tenants, you may need to specify the tenant by using the *--tenant* parameter. See [Sign into Azure interactively using the Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively) for details.

1. When prompted, follow the instructions to sign into Azure. Then complete the sign in process in the command line, viewing (and confirming if necessary) the details of the subscription containing your Foundry resource.
1. After you have signed in, enter the following command to run the application:

    ```powershell
    python tools-app.py
    ```

    The program should run in the terminal (if not, read the message it shows, fix what it says, and try again).

1. When prompted, enter `What's happening in San Francisco next month?` and review the response from your generative AI model.

    The response should include information retrieved using the *web_search* tool.

1. Try this follow-up question: `What hotels does Margie's Travel offer there?`

    The response should include information retrieved using the *file_search* tool.

1. When you're finished, enter `quit` to exit the program.

## Clean up

If you've finished exploring Microsoft Foundry, you should delete the resources you have created in this exercise to avoid incurring unnecessary Azure costs.

1. Open the [Azure portal](https://portal.azure.com) and view the contents of the resource group where you deployed the resources used in this exercise.
1. On the toolbar, select **Delete resource group**.
1. Enter the resource group name and confirm that you want to delete it.

---

*Lab flow based on Microsoft Learning's public AI-103 lab "Create a generative AI app that uses tools" (MIT License). Code by Hasit Mankad. Step-by-step guides for every lab: [learn.hasitmankad.com](https://learn.hasitmankad.com).*
