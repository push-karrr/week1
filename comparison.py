import os
from google import genai
from openai import OpenAI
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

# ===============================
# CONFIGURATION
# ===============================
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")  
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")  
PROMPT = "Explain quantum computing to a 10-year-old."

# ===============================
# GEMINI (Google AI Studio) CALL
# ===============================
gemini_client = genai.Client(api_key=GEMINI_API_KEY)

gemini_response = gemini_client.models.generate_content(
    model="gemini-2.5-flash",  
    contents=PROMPT
)
gemini_output = gemini_response.text.strip()

# ===============================
# OPENROUTER CALL
# ===============================
openrouter_client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)

openrouter_response = openrouter_client.chat.completions.create(
    model="meta-llama/llama-3-70b-instruct",  # You can change model name
    messages=[{"role": "user", "content": PROMPT}]
)
openrouter_output = openrouter_response.choices[0].message.content.strip()

# ===============================
# PRINT OUTPUTS
# ===============================
print("\n=== Gemini API Output ===\n")
print(gemini_output)
print("\n=== OpenRouter API Output ===\n")
print(openrouter_output)

# ===============================
# SAVE TO MARKDOWN REPORT
# ===============================
timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
filename = f"llm_comparison_report_{timestamp}.md"

with open(filename, "w", encoding="utf-8") as f:
    f.write(f"# LLM Output Comparison\n")
    f.write(f"**Prompt:** {PROMPT}\n\n")
    f.write("## Gemini API Output\n")
    f.write(gemini_output + "\n\n")
    f.write("## OpenRouter API Output\n")
    f.write(openrouter_output + "\n\n")
    f.write("## Discussion Points\n")
    f.write("- Tone differences\n")
    f.write("- Use of analogies or metaphors\n")
    f.write("- Factual clarity and correctness\n")
    f.write("- Structure and readability for the intended audience\n")

print(f"\n✅ Comparison report saved as: {filename}")
