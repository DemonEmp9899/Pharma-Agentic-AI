📊 AI Data Analyst – Automatic Data Exploration & Analysis

This project is an AI-powered data analysis assistant built with Python. It allows users to upload a CSV file, choose or write a prompt, and automatically generate & execute analysis code using a local LLM (Ollama).

🚀 Features

📁 Upload CSV files and preview the first 100 rows

💡 Suggested analyses (e.g., summary statistics, time-series plots, correlations, etc.)

✍️ Custom prompt support

🧠 Uses local LLM (Ollama) to:

Generate Python analysis code

Interpret user prompts

▶️ Run generated code safely inside the app

📈 Automatically displays:

Charts

Tables

Clean text output

🖥️ Simple, modern UI for smooth workflow

🧠 LLM Requirements

This app supports local LLMs using Ollama. Recommended models:

llama3.1 (best)

llama3

llama2 (works but slower and weaker)

mistral

To install Llama 3.1:

ollama pull llama3.1

To check available models:

ollama list

Make sure Ollama version is 0.1.34+:

ollama --version

🏗️ Project Structure project/ │── app.py # Main UI │── analyst.py # Core logic: LLM call, code generation, execution │── README.md # Documentation

🛠️ Installation 1️⃣ Clone the Repository git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git cd YOUR-REPO

2️⃣ Install Dependencies pip install -r requirements.txt

3️⃣ Install Ollama (for LLM code generation)

Download from: https://ollama.com/download

▶️ Running the App python app.py

Then open your browser at:

http://localhost:5000

🧪 How It Works

User uploads a CSV

App detects columns & shows suggested prompts

User selects or writes a prompt

Prompt is sent to the LLM (Ollama)

LLM returns Python code

App executes the code and shows:

Charts

Tables

Insights

Errors (if any)

📌 Example Prompts

“Summarize the dataset in 5 bullet points.”

“Plot the number of passengers over time.”

“Find missing values and visualize them.”

“Compute correlations and show a heatmap.”

“Perform a 12-month moving average on the time-series.”

🔒 Safety

All generated code runs in a controlled environment with restricted operations.

🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.




🏗️ Project Structure
pharma-agentic-backend/
│── app/
│   ├── agents/            # Market, Patent, Clinical, Web agents
│   ├── graph/             # LangGraph execution flow
│   ├── intelligence/      # Scoring, normalization, insights
│   ├── reports/           # PDF renderer & report builder
│   ├── api/               # FastAPI routes
│   ├── core/              # Config, logging, metrics
│   └── main.py            # App entrypoint
│
frontend/
│── app/                   # Next.js dashboard
│── components/            # UI components
│── lib/                   # API client
│
README.md
requirements.txt


📌 Example Queries

“Respiratory drug repurposing opportunities with low competition”

“Oncology molecules nearing patent expiry in India”

“Rare disease drugs with strong clinical readiness”

“CNS therapies with favorable market dynamics”

🎯 Design Philosophy

Decision Intelligence > Text Generation

Explainability > Black-box outputs

Structured reasoning > Prompt-only pipelines

Leadership-ready insights > Raw LLM responses

⚙️ Tech Stack

Backend: Python, FastAPI

Agent Orchestration: LangGraph

LLMs: OpenRouter

Frontend: Next.js, Tailwind CSS

Reporting: ReportLab (PDF)

Architecture: Modular, scalable, production-oriented

🤝 Contributing

Contributions are welcome!
Feel free to open an issue or submit a pull request for enhancements, bug fixes, or new agent ideas.
