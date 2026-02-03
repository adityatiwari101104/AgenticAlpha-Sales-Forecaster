 AgenticAlpha: Predictive CFO Agent
AgenticAlpha is an autonomous sales forecasting system that bridges the gap between complex Machine Learning models and natural language business queries.

The agent utilizes a ReAct (Reason + Act) loop to interpret user questions and execute a custom-trained XGBoost forecasting model for retail environments.

 Key Features
Autonomous Reasoning: Implements a ReAct logic loop to determine when to call external tools based on user intent.

ML Model Integration: Executes a pre-trained XGBoost (forecaster.json) model to provide real-time, data-driven sales predictions.

Interactive Web UI: Features a professional dashboard built with Streamlit for seamless user interaction.

Secure Environment: Configured with .env encapsulation to protect sensitive API credentials.

🛠️ Technical Stack
Orchestration: Python 3.12

AI Engine: OpenRouter API (LLM Reasoning)

Machine Learning: XGBoost, Pandas

Interface: Streamlit

⚙️ Installation & Usage
Clone the repository and install dependencies: pip install -r requirements.txt.

Add your OpenRouter API key to a .env file.

Launch the dashboard: streamlit run app.py.

Developed as a 2nd-year college research project focused on AI-driven financial analysis.

