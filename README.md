# PDF ChatBot

This project is a Streamlit web application that allows you to chat with your PDF documents. You can upload multiple PDF files, and the application will process them to answer your questions based on their content.

## Features

-   Upload multiple PDF files.
-   Ask questions about the content of the PDFs.
-   View the conversation history.
-   Uses OpenAI for embeddings and chat models.

## Getting Started

Follow these instructions to set up and run the project on your local machine.

### Prerequisites

-   Python 3.7+
-   Git

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/yash-sethi-24/PDF-ChatBot.git
    cd PDF-ChatBot
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    ```

3.  **Activate the virtual environment:**
    -   On Windows:
        ```bash
        venv\Scripts\activate
        ```
    -   On macOS/Linux:
        ```bash
        source venv/bin/activate
        ```

4.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```

5.  **Create a `.env` file:**
    Create a `.env` file in the root of the project and add your OpenAI API key:
    ```
    OPENAI_API_KEY="your_openai_api_key"
    ```

### Running the Application

To run the Streamlit application, use the following command:

```bash
streamlit run app.py
```

The application will open in your web browser.

## Project Structure

```
.
├── app.py              # Main Streamlit application file
├── appp.py             # Alternative/development version of the app
├── requirements.txt    # Project dependencies
├── .gitignore          # Files to be ignored by Git
└── README.md           # This file
```

## Technologies Used

-   **Streamlit:** For creating the web application interface.
-   **LangChain:** For building the conversational AI components.
-   **OpenAI:** For generating text embeddings and powering the chat model.
-   **FAISS:** For efficient similarity search in the vector store.
-   **PyPDF2:** For extracting text from PDF files.
-   **Dotenv:** For managing environment variables.
