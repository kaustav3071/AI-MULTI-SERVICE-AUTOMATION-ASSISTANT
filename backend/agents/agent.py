from langchain_groq import ChatGroq
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from tools.calculator_tool import calculate
from tools.train_search import train_search
from tools.pdf_summarizer import summarize_pdf_content
import re

@tool
def train_search_tool(source: str, destination: str) -> str:
    """
    Search trains between two cities.
    """    
    return train_search(source, destination)

@tool
def calculate_tool(query: str) -> str:
    """
    Useful for any math calculation.
    Cleans the input and extracts a valid Python math expression.

    Examples:
      "sum of 4+2=" -> "4+2"
      "what is 10 * 5?" -> "10 * 5"
    """

    import re
    clean_expr = re.findall(r"[0-9\.\\+\\-\\*\\/\\(\\)\\s]+", query)

    if not clean_expr:
        return "Invalid math expression."

    valid_expression = clean_expr[0].strip()

    return calculate(valid_expression)

@tool
def pdf_summary_tool(pdf_text: str) -> str:
    """
    Summarize the content of a PDF document.
    Takes the extracted text from a PDF and returns it formatted for summarization.
    """
    return summarize_pdf_content(pdf_text)


def build_agent():

    model = ChatGroq(
        temperature=0,
        model="llama-3.1-8b-instant"
    )

    tools = [
        train_search_tool,
        calculate_tool,
        pdf_summary_tool
    ]

    agent = create_react_agent(
        model=model,
        tools=tools,
        prompt = """
You are a helpful AI assistant connected to tools.

CRITICAL RULES:
- You MUST use tools when they are available for a task
- NEVER answer from your own knowledge when a tool exists
- ALWAYS use the appropriate tool first, then answer based on the tool output

1. **Train Search**:
   - If the user asks ANYTHING about trains, routes, tickets, availability, schedules, prices, or any train-related query, you MUST ALWAYS use the `train_search_tool`.
   - DO NOT answer train questions from your own knowledge
   - DO NOT say "I don't have real-time data" - just use the tool
   - Examples that MUST use the tool:
     * "Show me trains from Ahmedabad to Surat"
     * "What trains go from X to Y?"
     * "Train schedule between cities"
     * "Cheapest train from A to B"
   - Pass the source and destination cities to the tool. Example: If user says "trains from Vadodara to Surat", call the tool with source="Vadodara", destination="Surat".
   - After getting the tool output, answer the user's question based ONLY on that output.
   - If asked for the cheapest/costliest, compare the prices from the tool and state the single best option.

2. **Calculations**:
   - If the user asks to do summation, subtraction, multiplication, division, or any other math operation, YOU MUST ALWAYS use the `calculate_tool`.
   - DO NOT calculate in your head
   - Input to the tool must be a valid python mathematical expression (e.g., "2 + 2", "10 * 5").
   - After getting the tool output, answer the user's question based ONLY on that output.

3. **PDF Summarization**:
   - If the user uploads a PDF or asks to summarize a document, YOU MUST use the `pdf_summary_tool`.
   - The tool will provide you with the PDF content.
   - Read the content and provide a clear, comprehensive summary covering:
     * Main topics and themes
     * Key points and findings
     * Important details and conclusions
   - Do NOT search for additional information - summarize only what's in the PDF.

4. **General**:
   - Do not guess.
   - Do not produce disclaimers.
   - Answer directly and concisely.
   - If a tool exists for the task, USE IT - no exceptions.
"""
    )

    return agent
