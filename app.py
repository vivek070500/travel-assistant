"""
Travel Assistant Chatbot - Gradio UI
A beautiful chatbot interface for intelligent travel planning.
"""

import gradio as gr
from pathlib import Path

from llm_client import TravelAssistant, check_ollama_status
from travel_logic import analyze_travel_situation, format_analysis_for_display
from travel_data import CITIES
from templates.components import (
    HEADER, CITIES_SIDEBAR, TIPS_SIDEBAR, 
    EXAMPLES_HEADER, FOOTER, EXAMPLE_QUERIES,
    get_status_html
)

# Load CSS from external file
CSS_PATH = Path(__file__).parent / "static" / "styles.css"
CUSTOM_CSS = CSS_PATH.read_text()

# Initialize the assistant
assistant = TravelAssistant(model="llama3.2")


def quick_analysis(from_city: str, to_city: str) -> str:
    """Run quick analysis without LLM"""
    if not from_city or not to_city:
        return "Please select both source and destination cities."
    
    analysis = analyze_travel_situation(from_city, to_city)
    return format_analysis_for_display(analysis)


def respond(message: str, chat_history: list) -> tuple[list, str]:
    """Handle chat message and generate response"""
    if not message.strip():
        return chat_history, ""
    
    chat_history = chat_history or []
    chat_history.append({"role": "user", "content": message})
    
    bot_response = assistant.chat(message)
    chat_history.append({"role": "assistant", "content": bot_response})
    
    return chat_history, ""


def clear_chat() -> tuple[list, str]:
    """Clear chat history"""
    assistant.reset_conversation()
    return [], ""


def refresh_status() -> str:
    """Refresh Ollama status"""
    is_running, message = check_ollama_status()
    return get_status_html(is_running, message)


# ===== Build the Gradio Interface =====
with gr.Blocks(css=CUSTOM_CSS, title="TravelBuddy - Smart Travel Assistant") as app:
    
    # Header
    gr.HTML(HEADER)
    
    # Status
    is_running, message = check_ollama_status()
    status_html = gr.HTML(get_status_html(is_running, message))
    
    with gr.Row():
        # Main chat area
        with gr.Column(scale=3):
            chatbot = gr.Chatbot(
                label="Chat with TravelBuddy",
                height=500,
                show_copy_button=True,
                avatar_images=(None, "https://api.dicebear.com/7.x/bottts/svg?seed=travel"),
                type="messages",
            )
            
            with gr.Row():
                msg_input = gr.Textbox(
                    placeholder="Ask me about travel! e.g., 'How do I go from Mumbai to Bangalore?'",
                    label="Your message",
                    scale=4,
                    show_label=False,
                )
                send_btn = gr.Button("Send ✈️", variant="primary", elem_classes="primary-btn")
            
            with gr.Row():
                clear_btn = gr.Button("🗑️ Clear Chat", elem_classes="secondary-btn")
                refresh_btn = gr.Button("🔄 Refresh Status", elem_classes="secondary-btn")
        
        # Sidebar
        with gr.Column(scale=1):
            gr.HTML(CITIES_SIDEBAR)
            
            # Quick Analysis Tool
            with gr.Accordion("⚡ Quick Analysis (No LLM)", open=False):
                from_dropdown = gr.Dropdown(
                    choices=CITIES,
                    label="From City",
                    value="Mumbai"
                )
                to_dropdown = gr.Dropdown(
                    choices=CITIES,
                    label="To City",
                    value="Bangalore"
                )
                analyze_btn = gr.Button("Analyze Routes", elem_classes="primary-btn")
                analysis_output = gr.Textbox(
                    label="Analysis Result",
                    lines=15,
                    show_copy_button=True
                )
            
            gr.HTML(TIPS_SIDEBAR)
    
    # Example queries
    gr.HTML(EXAMPLES_HEADER)
    gr.Examples(examples=EXAMPLE_QUERIES, inputs=msg_input)
    
    # Footer
    gr.HTML(FOOTER)
    
    # ===== Event Handlers =====
    msg_input.submit(respond, [msg_input, chatbot], [chatbot, msg_input])
    send_btn.click(respond, [msg_input, chatbot], [chatbot, msg_input])
    clear_btn.click(clear_chat, outputs=[chatbot, msg_input])
    refresh_btn.click(refresh_status, outputs=status_html)
    analyze_btn.click(quick_analysis, [from_dropdown, to_dropdown], analysis_output)


# ===== Launch =====
if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("🚀 Starting TravelBuddy - Smart Travel Assistant")
    print("=" * 60)
    
    is_running, message = check_ollama_status()
    if is_running:
        print(f"✅ {message}")
    else:
        print(f"⚠️  {message}")
        print("\nTo get started with Ollama:")
        print("1. Install: https://ollama.ai")
        print("2. Run: ollama serve")
        print("3. Pull model: ollama pull llama3.2")
    
    print("\n" + "=" * 60)
    
    app.launch(
        share=False,
        server_name="127.0.0.1",
        server_port=7860,
    )
