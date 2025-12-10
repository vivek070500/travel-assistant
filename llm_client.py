"""
LLM Client Module - Handles interaction with Ollama for local LLM inference.
"""

import ollama
from travel_logic import (
    analyze_travel_situation, format_analysis_for_display,
    format_journey_for_display, get_cheapest_routes, get_fastest_routes,
    find_all_routes
)
from travel_data import normalize_city, CITIES
import re
import json

# System prompt for the travel assistant
SYSTEM_PROMPT = """You are TravelBuddy, an intelligent travel assistant that helps users find the best routes between Indian cities.

You have access to real-time travel data including:
- Flights (with potential delays and cancellations)
- Buses (reliable but slower)
- Trains (balance of cost and comfort)

When users ask about travel:
1. Extract the source and destination cities from their query
2. Analyze all available options including direct and connecting routes
3. Consider disruptions (delays/cancellations) and suggest alternatives
4. Compare costs and travel times
5. Provide clear recommendations based on their priorities (cheapest, fastest, best value)

Important guidelines:
- Always mention if there are flight disruptions and suggest alternatives
- When flights are cancelled/delayed, proactively suggest bus/train alternatives or connecting routes via other cities
- Compare total costs including any connections
- Be helpful, concise, and provide actionable recommendations

Available cities: Mumbai, Delhi, Bangalore, Hyderabad, Chennai, Kolkata, Pune, Ahmedabad, Jaipur, Goa

Format your responses clearly with:
- Route options with prices and durations
- Warnings about disruptions
- Your top recommendation based on the situation"""


def extract_cities_from_query(query: str) -> tuple[str | None, str | None]:
    """Extract source and destination cities from user query"""
    query_lower = query.lower()
    
    # Common patterns for travel queries
    patterns = [
        r"from\s+(\w+)\s+to\s+(\w+)",
        r"(\w+)\s+to\s+(\w+)",
        r"travel\s+(?:from\s+)?(\w+)\s+to\s+(\w+)",
        r"go\s+(?:from\s+)?(\w+)\s+to\s+(\w+)",
        r"going\s+(?:from\s+)?(\w+)\s+to\s+(\w+)",
        r"(\w+)\s*[-–→]\s*(\w+)",
    ]
    
    for pattern in patterns:
        match = re.search(pattern, query_lower)
        if match:
            city1, city2 = match.groups()
            # Check if these are valid cities
            city1_norm = normalize_city(city1)
            city2_norm = normalize_city(city2)
            
            if city1_norm in CITIES and city2_norm in CITIES:
                return city1_norm, city2_norm
    
    # Try to find any mentioned cities
    found_cities = []
    for city in CITIES:
        if city.lower() in query_lower:
            found_cities.append(city)
    
    if len(found_cities) >= 2:
        return found_cities[0], found_cities[1]
    
    return None, None


def get_travel_context(from_city: str, to_city: str) -> str:
    """Get formatted travel data to provide context to the LLM"""
    analysis = analyze_travel_situation(from_city, to_city)
    return format_analysis_for_display(analysis)


class TravelAssistant:
    """Travel Assistant powered by local LLM via Ollama"""
    
    def __init__(self, model: str = "llama3.2"):
        self.model = model
        self.conversation_history = []
        self.current_analysis = None
        
    def reset_conversation(self):
        """Reset the conversation history"""
        self.conversation_history = []
        self.current_analysis = None
    
    def _build_context_message(self, from_city: str, to_city: str) -> str:
        """Build context message with travel data"""
        analysis = analyze_travel_situation(from_city, to_city)
        self.current_analysis = analysis
        
        if "error" in analysis:
            return f"Error: {analysis['error']}"
        
        context = f"""
=== TRAVEL DATA FOR {from_city.upper()} → {to_city.upper()} ===

"""
        # Add disruption info
        if analysis["disruptions"]["has_disruptions"]:
            context += "⚠️ DISRUPTION ALERTS:\n"
            if analysis["disruptions"]["cancelled_count"] > 0:
                context += f"- {analysis['disruptions']['cancelled_count']} routes are CANCELLED\n"
            if analysis["disruptions"]["delayed_count"] > 0:
                context += f"- {analysis['disruptions']['delayed_count']} routes are DELAYED\n"
            context += "\n"
        
        # Add cheapest routes
        context += "CHEAPEST OPTIONS:\n"
        for i, route in enumerate(analysis["cheapest"][:5], 1):
            status = " ⚠️DISRUPTED" if route.has_disruption else ""
            context += f"{i}. {route.route_description}{status}\n"
            context += f"   Price: ₹{route.total_price:,.0f} | Duration: {route.total_duration:.1f}h\n"
            for leg in route.legs:
                if leg.status != "available":
                    context += f"   → {leg.operator}: {leg.status.upper()}"
                    if leg.delay_hours:
                        context += f" (delayed {leg.delay_hours}h)"
                    context += "\n"
        
        # Add fastest routes
        context += "\nFASTEST OPTIONS:\n"
        for i, route in enumerate(analysis["fastest"][:5], 1):
            status = " ⚠️DISRUPTED" if route.has_disruption else ""
            context += f"{i}. {route.route_description}{status}\n"
            context += f"   Price: ₹{route.total_price:,.0f} | Duration: {route.total_duration:.1f}h\n"
        
        # Add connecting routes if available
        if analysis["connecting_routes"]:
            context += "\nCONNECTING ROUTE OPTIONS (via intermediate cities):\n"
            for i, route in enumerate(analysis["connecting_routes"][:5], 1):
                if not any(leg.status == "cancelled" for leg in route.legs):
                    context += f"{i}. {route.route_description}\n"
                    context += f"   Price: ₹{route.total_price:,.0f} | Duration: {route.total_duration:.1f}h\n"
        
        context += f"\nTotal options found: {analysis['total_options']}\n"
        
        return context
    
    def chat(self, user_message: str) -> str:
        """Process user message and generate response"""
        
        # Extract cities from the query
        from_city, to_city = extract_cities_from_query(user_message)
        
        # Build messages for the LLM
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        
        # Add conversation history
        messages.extend(self.conversation_history)
        
        # If cities were found, add travel context
        context_info = ""
        if from_city and to_city:
            context_info = self._build_context_message(from_city, to_city)
            user_message_with_context = f"""User Query: {user_message}

{context_info}

Based on the above travel data, please provide helpful recommendations. If there are disruptions, suggest alternatives. Compare costs when relevant."""
        else:
            user_message_with_context = user_message
        
        messages.append({"role": "user", "content": user_message_with_context})
        
        try:
            # Call Ollama
            response = ollama.chat(
                model=self.model,
                messages=messages,
            )
            
            assistant_message = response["message"]["content"]
            
            # Update conversation history (store original query, not context-enhanced)
            self.conversation_history.append({"role": "user", "content": user_message})
            self.conversation_history.append({"role": "assistant", "content": assistant_message})
            
            # Keep conversation history manageable
            if len(self.conversation_history) > 20:
                self.conversation_history = self.conversation_history[-20:]
            
            return assistant_message
            
        except Exception as e:
            error_msg = str(e)
            if "connection" in error_msg.lower() or "refused" in error_msg.lower():
                return """❌ **Ollama is not running!**

To use this travel assistant, you need to:

1. Install Ollama: https://ollama.ai
2. Start Ollama: `ollama serve`
3. Pull a model: `ollama pull llama3.2`

Then try again!"""
            return f"❌ Error communicating with LLM: {error_msg}"
    
    def get_quick_analysis(self, from_city: str, to_city: str) -> str:
        """Get quick travel analysis without LLM (faster for simple queries)"""
        analysis = analyze_travel_situation(from_city, to_city)
        return format_analysis_for_display(analysis)


def check_ollama_status() -> tuple[bool, str]:
    """Check if Ollama is running and has the required model"""
    try:
        models = ollama.list()
        model_names = [m["name"] for m in models.get("models", [])]
        
        if not model_names:
            return False, "No models installed. Run: ollama pull llama3.2"
        
        # Check for recommended models
        recommended = ["llama3.2", "llama3.1", "llama3", "mistral", "llama2"]
        available_recommended = [m for m in recommended if any(m in name for name in model_names)]
        
        if available_recommended:
            return True, f"Ollama running with models: {', '.join(model_names[:5])}"
        else:
            return True, f"Models available: {', '.join(model_names[:5])}. Consider: ollama pull llama3.2"
            
    except Exception as e:
        return False, f"Ollama not running. Start with: ollama serve\nError: {str(e)}"

