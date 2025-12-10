"""
HTML Templates for TravelBuddy UI
Keeps HTML components separate from the main app logic.
"""

# Main header with logo and tagline
HEADER = """
<div class="main-header">
    <h1>✈️ TravelBuddy</h1>
    <p>Your AI-powered travel companion for navigating Indian cities</p>
</div>
"""

# Sidebar with available cities
CITIES_SIDEBAR = """
<div class="sidebar-box">
    <h3>🏙️ Available Cities</h3>
    <div>
        <span class="city-tag">Mumbai</span>
        <span class="city-tag">Delhi</span>
        <span class="city-tag">Bangalore</span>
        <span class="city-tag">Hyderabad</span>
        <span class="city-tag">Chennai</span>
        <span class="city-tag">Kolkata</span>
        <span class="city-tag">Pune</span>
        <span class="city-tag">Goa</span>
        <span class="city-tag">Jaipur</span>
        <span class="city-tag">Ahmedabad</span>
    </div>
</div>
"""

# Tips sidebar
TIPS_SIDEBAR = """
<div class="sidebar-box" style="margin-top: 1rem;">
    <h3>💡 Tips</h3>
    <ul class="tips-list">
        <li>Ask about delays & alternatives</li>
        <li>Compare flight vs bus costs</li>
        <li>Ask for cheapest or fastest routes</li>
        <li>Request connecting flight options</li>
    </ul>
</div>
"""

# Section header for examples
EXAMPLES_HEADER = '<h3 class="section-header">💬 Try These Queries</h3>'

# Footer
FOOTER = """
<div class="footer">
    <p>🚀 Powered by Ollama + Llama 3.2 | Built with Gradio</p>
    <p>Data is simulated for demonstration purposes</p>
</div>
"""

# Example queries for the chatbot
EXAMPLE_QUERIES = [
    ["How do I travel from Mumbai to Bangalore? What are my options?"],
    ["What if flights from Mumbai to Bangalore are cancelled? What alternatives do I have?"],
    ["I need the cheapest way to go from Delhi to Hyderabad"],
    ["Compare Mumbai to Bangalore by flight vs bus - which is better value?"],
    ["My flight from Mumbai to Bangalore is delayed. Should I take a bus instead or go via Hyderabad?"],
    ["What's the fastest way to reach Chennai from Mumbai?"],
]


def get_status_html(is_running: bool, message: str) -> str:
    """Generate status HTML based on Ollama status"""
    if is_running:
        return f"""<div class="status-box">
            <span class="status-ok">✅ Ollama Status: Running</span><br>
            <small>{message}</small>
        </div>"""
    else:
        return f"""<div class="status-box">
            <span class="status-error">❌ Ollama Status: Not Running</span><br>
            <small>{message}</small>
        </div>"""

