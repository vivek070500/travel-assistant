"""
Travel Logic Module - Handles route finding, alternatives, and cost comparison.
"""

from travel_data import (
    TravelOption, get_all_options, get_flights, get_buses, 
    get_trains, get_connecting_cities, normalize_city, CITIES
)
from dataclasses import dataclass
from typing import Optional

@dataclass
class Journey:
    """Represents a complete journey with one or more legs"""
    legs: list[TravelOption]
    total_price: float
    total_duration: float
    has_disruption: bool
    route_description: str
    
    def to_dict(self):
        return {
            "legs": [leg.to_dict() for leg in self.legs],
            "total_price": f"₹{self.total_price:,.0f}",
            "total_duration": f"{self.total_duration:.1f} hours",
            "has_disruption": self.has_disruption,
            "route": self.route_description
        }

def find_direct_routes(from_city: str, to_city: str) -> list[Journey]:
    """Find all direct routes between two cities"""
    options = get_all_options(from_city, to_city)
    journeys = []
    
    for mode_name, mode_options in options.items():
        for option in mode_options:
            has_disruption = option.status in ["delayed", "cancelled"]
            journeys.append(Journey(
                legs=[option],
                total_price=option.price,
                total_duration=option.duration_hours + (option.delay_hours or 0),
                has_disruption=has_disruption,
                route_description=f"{option.from_city} → {option.to_city} ({option.mode})"
            ))
    
    return journeys

def find_connecting_routes(from_city: str, to_city: str, max_connections: int = 1) -> list[Journey]:
    """Find routes with connections through intermediate cities"""
    connecting_cities = get_connecting_cities(from_city, to_city)
    journeys = []
    
    for via_city in connecting_cities:
        # Get options for first leg
        first_leg_options = get_all_options(from_city, via_city)
        second_leg_options = get_all_options(via_city, to_city)
        
        # Combine all possible combinations
        for mode1, options1 in first_leg_options.items():
            for opt1 in options1:
                for mode2, options2 in second_leg_options.items():
                    for opt2 in options2:
                        # Skip if first leg is cancelled
                        if opt1.status == "cancelled":
                            continue
                            
                        has_disruption = opt1.status == "delayed" or opt2.status in ["delayed", "cancelled"]
                        
                        # Add connection time (2 hours for different modes, 1 hour for same)
                        connection_time = 1.0 if opt1.mode == opt2.mode else 2.0
                        
                        total_duration = (
                            opt1.duration_hours + 
                            (opt1.delay_hours or 0) + 
                            connection_time +
                            opt2.duration_hours +
                            (opt2.delay_hours or 0)
                        )
                        
                        journeys.append(Journey(
                            legs=[opt1, opt2],
                            total_price=opt1.price + opt2.price,
                            total_duration=total_duration,
                            has_disruption=has_disruption,
                            route_description=f"{opt1.from_city} → {via_city} ({opt1.mode}) → {opt2.to_city} ({opt2.mode})"
                        ))
    
    return journeys

def find_all_routes(from_city: str, to_city: str) -> dict:
    """Find all possible routes including direct and connecting"""
    direct = find_direct_routes(from_city, to_city)
    connecting = find_connecting_routes(from_city, to_city)
    
    return {
        "direct": direct,
        "connecting": connecting,
        "all": direct + connecting
    }

def get_cheapest_routes(routes: list[Journey], top_n: int = 5) -> list[Journey]:
    """Get cheapest routes sorted by price"""
    available = [r for r in routes if not any(leg.status == "cancelled" for leg in r.legs)]
    return sorted(available, key=lambda x: x.total_price)[:top_n]

def get_fastest_routes(routes: list[Journey], top_n: int = 5) -> list[Journey]:
    """Get fastest routes sorted by duration"""
    available = [r for r in routes if not any(leg.status == "cancelled" for leg in r.legs)]
    return sorted(available, key=lambda x: x.total_duration)[:top_n]

def get_best_value_routes(routes: list[Journey], top_n: int = 5) -> list[Journey]:
    """Get best value routes considering both price and time"""
    available = [r for r in routes if not any(leg.status == "cancelled" for leg in r.legs)]
    
    # Normalize price and duration to 0-1 scale
    if not available:
        return []
    
    max_price = max(r.total_price for r in available)
    min_price = min(r.total_price for r in available)
    max_duration = max(r.total_duration for r in available)
    min_duration = min(r.total_duration for r in available)
    
    def value_score(route):
        price_range = max_price - min_price if max_price != min_price else 1
        duration_range = max_duration - min_duration if max_duration != min_duration else 1
        
        price_score = (route.total_price - min_price) / price_range
        duration_score = (route.total_duration - min_duration) / duration_range
        
        # Lower is better (weighted: 60% price, 40% duration)
        return 0.6 * price_score + 0.4 * duration_score
    
    return sorted(available, key=value_score)[:top_n]

def get_alternative_routes_for_disruption(from_city: str, to_city: str, original_route: Journey) -> list[Journey]:
    """Find alternative routes when there's a disruption on the original route"""
    all_routes = find_all_routes(from_city, to_city)
    
    # Filter out routes with the same disrupted leg
    alternatives = []
    for route in all_routes["all"]:
        # Skip if any leg is cancelled
        if any(leg.status == "cancelled" for leg in route.legs):
            continue
        
        # Skip if it's the same route
        if route.route_description == original_route.route_description:
            continue
        
        alternatives.append(route)
    
    return alternatives

def analyze_travel_situation(from_city: str, to_city: str) -> dict:
    """Comprehensive analysis of travel options between two cities"""
    from_city = normalize_city(from_city)
    to_city = normalize_city(to_city)
    
    if from_city not in CITIES:
        return {"error": f"Source city '{from_city}' not found. Available cities: {', '.join(CITIES)}"}
    if to_city not in CITIES:
        return {"error": f"Destination city '{to_city}' not found. Available cities: {', '.join(CITIES)}"}
    if from_city == to_city:
        return {"error": "Source and destination cities cannot be the same"}
    
    all_routes = find_all_routes(from_city, to_city)
    
    # Check for disruptions
    disrupted_routes = [r for r in all_routes["all"] if r.has_disruption]
    cancelled_routes = [r for r in all_routes["all"] if any(leg.status == "cancelled" for leg in r.legs)]
    delayed_routes = [r for r in all_routes["all"] if any(leg.status == "delayed" for leg in r.legs)]
    
    return {
        "from_city": from_city,
        "to_city": to_city,
        "direct_routes": all_routes["direct"],
        "connecting_routes": all_routes["connecting"],
        "cheapest": get_cheapest_routes(all_routes["all"]),
        "fastest": get_fastest_routes(all_routes["all"]),
        "best_value": get_best_value_routes(all_routes["all"]),
        "disruptions": {
            "has_disruptions": len(disrupted_routes) > 0,
            "cancelled_count": len(cancelled_routes),
            "delayed_count": len(delayed_routes),
            "delayed_routes": delayed_routes,
            "cancelled_routes": cancelled_routes
        },
        "total_options": len(all_routes["all"])
    }

def format_journey_for_display(journey: Journey) -> str:
    """Format a journey for nice display"""
    lines = []
    lines.append(f"🛤️ Route: {journey.route_description}")
    lines.append(f"💰 Total Cost: ₹{journey.total_price:,.0f}")
    lines.append(f"⏱️ Total Duration: {journey.total_duration:.1f} hours")
    
    if journey.has_disruption:
        lines.append("⚠️ Warning: This route has disruptions!")
    
    lines.append("\nLegs:")
    for i, leg in enumerate(journey.legs, 1):
        status_emoji = "✅" if leg.status == "available" else ("⏳" if leg.status == "delayed" else "❌")
        lines.append(f"  {i}. {status_emoji} {leg.mode.title()} by {leg.operator}")
        lines.append(f"     {leg.from_city} → {leg.to_city}")
        lines.append(f"     ₹{leg.price:,.0f} | {leg.duration_hours:.1f}h | {leg.departure_time} - {leg.arrival_time}")
        if leg.status == "delayed":
            lines.append(f"     ⚠️ Delayed by {leg.delay_hours:.1f} hours")
        elif leg.status == "cancelled":
            lines.append(f"     ❌ CANCELLED")
    
    return "\n".join(lines)

def format_analysis_for_display(analysis: dict) -> str:
    """Format complete analysis for display"""
    if "error" in analysis:
        return f"❌ Error: {analysis['error']}"
    
    lines = []
    lines.append(f"📍 Travel Analysis: {analysis['from_city']} → {analysis['to_city']}")
    lines.append("=" * 50)
    
    # Disruption alerts
    if analysis["disruptions"]["has_disruptions"]:
        lines.append("\n⚠️ DISRUPTION ALERTS:")
        if analysis["disruptions"]["cancelled_count"] > 0:
            lines.append(f"  ❌ {analysis['disruptions']['cancelled_count']} routes cancelled")
        if analysis["disruptions"]["delayed_count"] > 0:
            lines.append(f"  ⏳ {analysis['disruptions']['delayed_count']} routes delayed")
    
    # Cheapest options
    lines.append("\n💰 CHEAPEST OPTIONS:")
    for i, route in enumerate(analysis["cheapest"][:3], 1):
        lines.append(f"  {i}. {route.route_description}")
        lines.append(f"     ₹{route.total_price:,.0f} | {route.total_duration:.1f}h")
    
    # Fastest options
    lines.append("\n⚡ FASTEST OPTIONS:")
    for i, route in enumerate(analysis["fastest"][:3], 1):
        lines.append(f"  {i}. {route.route_description}")
        lines.append(f"     ₹{route.total_price:,.0f} | {route.total_duration:.1f}h")
    
    # Best value options
    lines.append("\n⭐ BEST VALUE (Price + Time balanced):")
    for i, route in enumerate(analysis["best_value"][:3], 1):
        lines.append(f"  {i}. {route.route_description}")
        lines.append(f"     ₹{route.total_price:,.0f} | {route.total_duration:.1f}h")
    
    lines.append(f"\n📊 Total options found: {analysis['total_options']}")
    
    return "\n".join(lines)

