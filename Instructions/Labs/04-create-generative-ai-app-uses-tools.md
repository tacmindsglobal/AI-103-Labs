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

> **About the screenshots**: The screenshots show an example project. Your names (project, resource, resource group) will be different, and the Azure portal changes from time to time, so a button may look slightly different on your screen.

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

1. Open a web browser (for example **Microsoft Edge**). In the address bar at the top, type `https://ai.azure.com` and press **Enter**. This opens the [Microsoft Foundry portal](https://ai.azure.com).

1. Sign in with your Azure account. In a hosted lab, use the username and password that your lab gives you.

    If tips or a quick start pane open the first time you sign in, close them (select the **X** in their top-right corner).

1. If it is not already enabled, in the tool bar at the top of the page, enable the **New Foundry** option.

1. You now see the **All resources** page. At the top right of the page, select **Create project**.

    ![The All resources page with the Create project button](media/lab04/01-create-project.jpg)

1. The **Create a project** window opens.
    1. In **Project name**, type a unique name for your project (for example, your initials and `ai103-lab04`).
    1. If the settings under **Advanced options** are hidden, select **Advanced options** to show them.

    ![The Create a project window: Project name and Advanced options](media/lab04/02-project-name.jpg)

1. Check the settings under **Advanced options**:
    - **Foundry resource**: keep the default name (usually *{project_name}-resource*).
    - **Region**: select the box and choose any of the **AI Foundry recommended** regions in **[this list](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#region-availability)** (for example, **East US 2**).
    - **Subscription**: your Azure subscription (usually already selected).
    - **Resource group**: select an existing resource group, or select **Create new resource group** under the box to create one.

    Scroll down inside the window to see all the settings.

    > **Hosted labs**: At the bottom of the window, find the switch **Set up recommended resources so I can explore everything Foundry has to offer** (marked **2** in the screenshot). It's **on** by default. Select it to turn it **off**, so that you create each resource yourself by following these steps.

    Then select **Create** at the bottom right of the window (marked **3**).

    ![The bottom of the Create a project window: Region, the recommended resources switch, and the Create button](media/lab04/03-project-settings.jpg)

1. Wait for your project to be created. This can take a minute or two. When it's ready, your project opens, with a menu on the left side of the page (**Home**, **Catalog**, **Agents**, **Models**, and more).

## Deploy a model

Next, let's deploy a model that you'll use in your chat application.

1. In the menu on the left, select **Catalog** (marked **1**). Then, at the top of the page, select the **Models** tab (marked **2**). This is the Microsoft Foundry model catalog.

    > **Note**: The lab from Microsoft calls this the **Discover** page. In the current portal, it's **Catalog** in the left menu.

1. In the **Search** box (marked **3**), type `gpt-5.2`.

    ![The Catalog page: Catalog in the left menu, the Models tab, and the Search box](media/lab04/04-catalog-models.jpg)

1. The search results appear. Select the **gpt-5.2** card (not *gpt-5.2-codex*) to open its model card.

    ![Search results with the gpt-5.2 card](media/lab04/05-search-results.jpg)

1. Review the model card. Then, at the top right, select **Deploy** (marked **1**), and in the list that opens, select **Default settings** (marked **2**).

    > **Hosted labs**: Before you deploy, make sure the deployment name is exactly `gpt-5.2`. The lab environment may deny other names. (With **Default settings**, the deployment name is the model name, *gpt-5.2*.)

    ![The gpt-5.2 model card with the Deploy button and Default settings](media/lab04/06-deploy-default.jpg)

1. When the model has been deployed, it will open in the model playground.

## Experiment with tools in the playground

Before developing a chat application, let's explore how the model responds in the playground. This will help you understand why grounding data matters.

1. After deploying your model, you should be in the playground with that model selected. If not, select **Build** in the top menu bar, then select **Deployments** on the left, and then select the model you deployed.

1. In the model playground, in the pane on the left, ensure that your **gpt-5.2** model is selected: the box at the top shows **Model: gpt-5.2** (marked **1** in the screenshot below).

1. In the **Instructions** box (marked **2**), select the existing text, delete it, and enter the following prompt:

    ```
    You are a travel assistant that provides information on travel services available from Margie's Travel.
    ```

    ![The model playground: the Model box, the Instructions box, and the Tools section](media/lab04/07-playground.jpg)

1. On the right side, in the chat box at the bottom (**Chat with the model...**), enter the query `What are some recommended tourist activities in New York next month?` and press **Enter**. Review the response.

    The response should be fairly generic — the model provides general knowledge based on its training data, but doesn't have access to current information about what's happening in New York next month.

1. In the pane on the left, under the instructions, find the **Tools** section (marked **3**). Select **Add**, and add the **web_search** tool.

1. In the chat box, enter the same query `What are some recommended tourist activities in New York next month?` and review the response.

    This time, the model uses the *web_search* tool to find current information about activities in New York.

## Create an app that uses tools

Now that you've seen how tools can extend a model's capabilities in the playground, let's build a client application that uses tools to provide travel advice for Margie's Travel customers.

# Get the endpoint

You'll need an endpoint to connect to the model from a client application. In this exercise, we're going to use the OpenAI SDK to chat with the model; and we'll use the Azure OpenAI endpoint with Entra ID authentication to connect to it.

> **Note**: As an alternative to Entra ID authentication, you could use the API Key for the project. Using Entra ID authentication is preferred whenever possible.

1. In the menu on the left, select **Home** (marked **1** in the screenshot below).

1. The Home page opens with **Welcome, ...** at the top. Scroll down a little: you'll see three boxes side by side: **API key**, **Project endpoint**, and **Azure OpenAI endpoint**.

1. Find the **Azure OpenAI endpoint** box (the one on the right, marked **2**; its address contains **openai.azure.com**). Select the **copy** icon at the right end of that box.

    > **Tip**: You'll use the **Azure OpenAI Endpoint** in this exercise, <u>not</u> the project endpoint! The project endpoint (the middle box) contains **services.ai.azure.com** — don't copy that one.

    ![The Home page: Home in the left menu, and the Azure OpenAI endpoint box with its copy icon](media/lab04/08-home-endpoint.jpg)

1. Open **Notepad** (select **Start**, type *Notepad*, and open it) and paste the address there for now (*Ctrl+V*). You'll need it in a few minutes.

### Get the application files from GitHub

The initial application files you'll need to develop your chat application are provided in a GitHub repo.

1. Open **Visual Studio Code** (select **Start**, type *Visual Studio Code*, and open it).

1. Press **Ctrl+Shift+P**. A search box (the **Command Palette**) opens at the top center of the window.

1. Type `Git: Clone`, and select **Git: Clone** in the list.

    ![The Command Palette with Git: Clone](media/lab04/09-command-palette.jpg)

1. In the same box, paste this address and press **Enter** (or select **Clone from URL**):

    ```
    https://github.com/tacmindsglobal/AI-103-Labs
    ```

    ![Clone from URL (your screen shows the address above)](media/lab04/10-clone-from-url.jpg)

1. A folder window opens. Choose any local folder (for example, **Documents**), and select **Select as Repository Destination**. Wait a few seconds while the files download.

1. When the cloning finishes, a message appears at the bottom right of Visual Studio Code, asking if you'd like to open the cloned repository. Select **Open**.

1. You may be prompted to confirm you trust the authors. If you see the question **Do you trust the authors of the files in this folder?**, select **Yes, I trust the authors**.

1. Check: the **Explorer** pane on the left now shows the folder **AI-103-LABS**, with the folders **Instructions** and **labfiles** inside.

### Prepare the application configuration

1. In Visual Studio Code, view the **Extensions** pane: in the bar on the far left, select the **Extensions** icon (four small squares, marked **1**), or press **Ctrl+Shift+X**.

1. In the search box at the top of the Extensions pane, type `Python`. Select **Python** by **Microsoft** (marked **2**). If you see an **Install** button (marked **3**), select it. If you see **Uninstall** or **Disable** instead, the extension is already installed.

    ![The Extensions pane with the Python extension and its Install button](media/lab04/11-python-extension.jpg)

1. Create a Python environment for the app:
    1. Press **Ctrl+Shift+P** to open the **Command Palette**, type `Python: Select Interpreter`, and select it.
    1. Select an existing environment if you have one, or select **Create Virtual Environment**, then **Venv**, and then your **Python 3.13** installation.
    1. If you're asked which dependencies to install, you can select the *requirements.txt* file in the */labfiles/tools/python/tools-app* folder; but it's OK if you don't - we'll install them later!
    1. Wait until Visual Studio Code has created the environment (you'll see a **.venv** folder appear in the Explorer pane).

1. Go back to the Explorer pane: in the bar on the far left, select the **Explorer** icon (two pages, at the top), or press **Ctrl+Shift+E**. Expand the folders by selecting them, in this order: **labfiles** > **tools** > **python** > **tools-app**. The application files include:
    - **brochures** (a folder containing Margie's Travel brochures)
    - **.env** (the application configuration file)
    - **requirements.txt** (the Python package dependencies that need to be installed)
    - **tools-app.py** (the code file for the application)
    - **tools-app-complete.py** (the finished code, if you get stuck)

1. **Right-click** the **tools-app** folder, and select **Open in Integrated Terminal**. A terminal opens at the bottom of the window.

    ![Right-click a folder and select Open in Integrated Terminal (in this lab the folder is tools-app)](media/lab04/12-open-terminal.jpg)

    *The screenshot is from another lab, so the folder names are different. In this lab, right-click the **tools-app** folder.*

    > **Note**: Opening the terminal in Visual Studio Code will automatically activate the Python environment. If you see an error that **running scripts is disabled on this system**, run this command in the terminal, then close the terminal (select the trash can icon at the top right of the terminal) and open it again:
    >
    > ```powershell
    > Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
    > ```

1. Check the terminal prompt (the last line in the terminal). It must:
    - start with **(.venv)**, which shows that the Python environment you created is active, and
    - end with **tools-app>**, which shows that the terminal is open in the */labfiles/tools/python/tools-app* folder.

1. Install the OpenAI SDK, Azure identity, and other required packages: copy the following command, select the terminal, paste it (*Ctrl+V*), and press **Enter**:

    ```
    pip install -r requirements.txt
    ```

    Wait until the installation finishes and you see **Successfully installed** followed by a list of packages.

1. In the **Explorer** pane, in the **tools-app** folder, select the **.env** file to open it. Then update the configuration values:
    - In **AZURE_OPENAI_ENDPOINT**, replace `your_azure_openai_endpoint` with the **Azure OpenAI Endpoint** you copied into Notepad. Keep the quotation marks around it.
    - In **MODEL_DEPLOYMENT**, replace `your_model_deployment` with the exact name of your deployment: `gpt-5.2`.

    When you're done, the file looks like this (with your own endpoint address):

    ![The .env file with the two values filled in](media/lab04/13-env-file.jpg)

    *The screenshot is from another lab, so the folder names above the file are different; the two lines look the same.*

    > **Tip**: Copy the **Azure OpenAI Endpoint** (not the project endpoint!) from the project home page in the Foundry portal, and enter the exact deployment name assigned to your deployment in the `MODEL_DEPLOYMENT` setting.

    Save the modified configuration file: press **Ctrl+S**. (The white dot on the file's tab disappears when it's saved.)

### Write code to implement chat with tools

1. In the **Explorer** pane, in the **tools-app** folder, select the **tools-app.py** file to open it.
1. Review the existing code. You will add code to use the OpenAI SDK to access your model.

    > **How to paste each code block (so the spaces are always right)**: in **tools-app.py**, find the line `# >>> PASTE CODE BLOCK n HERE <<<` for that block. **Triple-click** the line to select the whole line, then paste (*Ctrl+V*). Each code block already has the right spaces at the start of every line for its place in the file, so don't add or remove any spaces.
    >
    > To copy a code block on this page, hover over it and select the **copy** icon at its top right.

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

1. Save the changes to the code file: press **Ctrl+S**.

1. Select the terminal at the bottom of the window. Then use the following command to sign into Azure: copy it, paste it into the terminal, and press **Enter**.

    ```powershell
    az login
    ```

    > **Note**: In most scenarios, just using *az login* will be sufficient. However, if you have subscriptions in multiple tenants, you may need to specify the tenant by using the *--tenant* parameter. See [Sign into Azure interactively using the Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively) for details.

1. When prompted, follow the instructions to sign into Azure: a sign-in window opens (it can open behind Visual Studio Code). Choose or enter the **same account you used in the Foundry portal** (in a hosted lab, the username and password your lab gives you).

1. Go back to the terminal and complete the sign in process in the command line. You'll see a table under **[Tenant and subscription selection]**, viewing (and confirming if necessary) the details of the subscription containing your Foundry resource:
    - Check that the subscription marked with **\*** (marked **1**) is the one that contains your Foundry resource.
    - At the line **Select a subscription and tenant (Type a number or Enter for no changes)** (marked **2**), press **Enter** to keep it, or type the number of the right subscription and press **Enter**.

    ![The az login subscription selection in the terminal](media/lab04/14-az-login.jpg)

1. After you have signed in, enter the following command in the terminal to run the application:

    ```powershell
    python tools-app.py
    ```

    The program should run in the terminal. You'll see **Creating vector store and uploading files...**, then **Vector store created with 6 files.**, and then the question **Enter a question (or type "quit" to exit):**. (If not, read the message it shows, fix what it says, and try again.)

1. When prompted, enter `What's happening in San Francisco next month?` and review the response from your generative AI model.

    The response should include information retrieved using the *web_search* tool.

1. Try this follow-up question: `What hotels does Margie's Travel offer there?`

    The response should include information retrieved using the *file_search* tool.

1. When you're finished, enter `quit` to exit the program. You'll see **Cleaned up: vector store and uploaded brochures deleted.**

## Clean up

If you've finished exploring Microsoft Foundry, you should delete the resources you have created in this exercise to avoid incurring unnecessary Azure costs.

> **Hosted labs**: Follow your lab provider's instructions for ending the lab. The steps below are for your own Azure subscription.

1. In your browser, open a new tab and go to the [Azure portal](https://portal.azure.com) at `https://portal.azure.com`. Sign in with the same account if you're asked.

1. Under **Azure services**, select **Resource groups**.

    ![The Azure portal home page with Resource groups](media/lab04/15-resource-groups.jpg)

1. In the list, select the resource group where you deployed the resources used in this exercise, and view its contents. Check that it holds only the resources from this exercise.

1. On the toolbar at the top of the resource group page, select **Delete resource group**.

1. Enter the resource group name in the box (marked **1**) and confirm that you want to delete it: select **Delete** (marked **2**), and confirm again if you're asked.

    ![The Delete a resource group window: the name box and the Delete button](media/lab04/16-delete-resource-group.jpg)

    The deletion runs in the background. You can follow it under **Notifications** (the bell icon at the top of the portal).

---

*Lab flow based on Microsoft Learning's public AI-103 lab "Create a generative AI app that uses tools" (MIT License). Code by Hasit Mankad. Step-by-step guides for every lab: [learn.hasitmankad.com](https://learn.hasitmankad.com).*
