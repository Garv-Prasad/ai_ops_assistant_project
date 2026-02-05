Step 1: Clone the repository

git clone <repository-url>
cd ai_ops_assistant

Step 2: Create a virtual environment

python -m venv venv

Step 3: Activate the virtual environment

Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

Step 4: Install dependencies

pip install -r requirements.txt

Step 5: Set environment variables

Create a file named .env using .env.example as reference.

Add the following keys with valid values:

OPENAI_API_KEY
GITHUB_TOKEN
OPENWEATHER_API_KEY

The application will not run without these keys.

Step 6: Run the project locally (one command)

uvicorn main:app --reload

Expected output:

Uvicorn running on http://127.0.0.1:8000

Step 7: Open the API interface

Open a browser and go to:

http://127.0.0.1:8000/docs

Step 8: Execute a core use case

Select POST /run
Click “Try it out”
Provide a natural-language query, for example:

Find popular Python AI repositories and weather in Bangalore

Click “Execute”."# ai_ops_assistant" 
"# ai_ops_assistant_project" 
