"""
Travel Data Module - Contains mock data for flights, buses, and trains
between major Indian cities with prices, schedules, and availability.
"""

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Optional
import random

@dataclass
class TravelOption:
    mode: str  # flight, bus, train
    from_city: str
    to_city: str
    price: float  # in INR
    duration_hours: float
    departure_time: str
    arrival_time: str
    operator: str
    status: str  # available, delayed, cancelled
    delay_hours: Optional[float] = None
    
    def to_dict(self):
        return {
            "mode": self.mode,
            "from": self.from_city,
            "to": self.to_city,
            "price": f"₹{self.price:,.0f}",
            "duration": f"{self.duration_hours:.1f} hours",
            "departure": self.departure_time,
            "arrival": self.arrival_time,
            "operator": self.operator,
            "status": self.status,
            "delay": f"{self.delay_hours:.1f} hours" if self.delay_hours else None
        }

# Major Indian cities for travel routes
CITIES = [
    "Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai", 
    "Kolkata", "Pune", "Ahmedabad", "Jaipur", "Goa"
]

# Flight data between cities (direct routes)
FLIGHT_ROUTES = {
    ("Mumbai", "Bangalore"): [
        {"operator": "IndiGo", "price": 4500, "duration": 1.5, "dep": "06:00", "arr": "07:30"},
        {"operator": "Air India", "price": 5200, "duration": 1.5, "dep": "09:00", "arr": "10:30"},
        {"operator": "SpiceJet", "price": 3800, "duration": 1.5, "dep": "14:00", "arr": "15:30"},
        {"operator": "Vistara", "price": 6500, "duration": 1.5, "dep": "18:00", "arr": "19:30"},
    ],
    ("Mumbai", "Hyderabad"): [
        {"operator": "IndiGo", "price": 3200, "duration": 1.25, "dep": "07:00", "arr": "08:15"},
        {"operator": "Air India", "price": 4000, "duration": 1.25, "dep": "12:00", "arr": "13:15"},
        {"operator": "SpiceJet", "price": 2800, "duration": 1.25, "dep": "17:00", "arr": "18:15"},
    ],
    ("Hyderabad", "Bangalore"): [
        {"operator": "IndiGo", "price": 2500, "duration": 1.0, "dep": "08:00", "arr": "09:00"},
        {"operator": "Air India", "price": 3200, "duration": 1.0, "dep": "13:00", "arr": "14:00"},
        {"operator": "SpiceJet", "price": 2200, "duration": 1.0, "dep": "19:00", "arr": "20:00"},
    ],
    ("Mumbai", "Delhi"): [
        {"operator": "IndiGo", "price": 5500, "duration": 2.0, "dep": "06:00", "arr": "08:00"},
        {"operator": "Air India", "price": 6200, "duration": 2.0, "dep": "10:00", "arr": "12:00"},
        {"operator": "Vistara", "price": 7500, "duration": 2.0, "dep": "16:00", "arr": "18:00"},
    ],
    ("Delhi", "Bangalore"): [
        {"operator": "IndiGo", "price": 6000, "duration": 2.5, "dep": "07:00", "arr": "09:30"},
        {"operator": "Air India", "price": 7000, "duration": 2.5, "dep": "14:00", "arr": "16:30"},
        {"operator": "SpiceJet", "price": 5200, "duration": 2.5, "dep": "20:00", "arr": "22:30"},
    ],
    ("Mumbai", "Chennai"): [
        {"operator": "IndiGo", "price": 4800, "duration": 1.75, "dep": "08:00", "arr": "09:45"},
        {"operator": "Air India", "price": 5500, "duration": 1.75, "dep": "15:00", "arr": "16:45"},
    ],
    ("Chennai", "Bangalore"): [
        {"operator": "IndiGo", "price": 2000, "duration": 0.75, "dep": "09:00", "arr": "09:45"},
        {"operator": "SpiceJet", "price": 1800, "duration": 0.75, "dep": "17:00", "arr": "17:45"},
    ],
    ("Mumbai", "Pune"): [
        {"operator": "IndiGo", "price": 2500, "duration": 0.75, "dep": "07:00", "arr": "07:45"},
    ],
    ("Pune", "Bangalore"): [
        {"operator": "IndiGo", "price": 3500, "duration": 1.25, "dep": "10:00", "arr": "11:15"},
        {"operator": "SpiceJet", "price": 3000, "duration": 1.25, "dep": "16:00", "arr": "17:15"},
    ],
    ("Mumbai", "Goa"): [
        {"operator": "IndiGo", "price": 3500, "duration": 1.0, "dep": "08:00", "arr": "09:00"},
        {"operator": "SpiceJet", "price": 2800, "duration": 1.0, "dep": "14:00", "arr": "15:00"},
    ],
    ("Goa", "Bangalore"): [
        {"operator": "IndiGo", "price": 3000, "duration": 1.0, "dep": "11:00", "arr": "12:00"},
    ],
    ("Hyderabad", "Chennai"): [
        {"operator": "IndiGo", "price": 2800, "duration": 1.0, "dep": "08:00", "arr": "09:00"},
        {"operator": "Air India", "price": 3500, "duration": 1.0, "dep": "15:00", "arr": "16:00"},
    ],
    ("Delhi", "Hyderabad"): [
        {"operator": "IndiGo", "price": 5000, "duration": 2.0, "dep": "07:00", "arr": "09:00"},
        {"operator": "Vistara", "price": 6500, "duration": 2.0, "dep": "14:00", "arr": "16:00"},
    ],
}

# Bus routes (longer but cheaper)
BUS_ROUTES = {
    ("Mumbai", "Bangalore"): [
        {"operator": "VRL Travels", "price": 1200, "duration": 14.0, "dep": "18:00", "arr": "08:00"},
        {"operator": "Neeta Travels", "price": 1500, "duration": 13.0, "dep": "19:00", "arr": "08:00"},
        {"operator": "Paulo Travels", "price": 1800, "duration": 12.0, "dep": "20:00", "arr": "08:00"},
    ],
    ("Mumbai", "Hyderabad"): [
        {"operator": "VRL Travels", "price": 900, "duration": 10.0, "dep": "19:00", "arr": "05:00"},
        {"operator": "Neeta Travels", "price": 1100, "duration": 9.0, "dep": "20:00", "arr": "05:00"},
    ],
    ("Hyderabad", "Bangalore"): [
        {"operator": "KSRTC", "price": 700, "duration": 8.0, "dep": "21:00", "arr": "05:00"},
        {"operator": "Orange Travels", "price": 850, "duration": 7.0, "dep": "22:00", "arr": "05:00"},
    ],
    ("Mumbai", "Pune"): [
        {"operator": "Neeta Travels", "price": 400, "duration": 3.5, "dep": "06:00", "arr": "09:30"},
        {"operator": "VRL Travels", "price": 350, "duration": 4.0, "dep": "Every hour", "arr": "4 hrs later"},
    ],
    ("Pune", "Bangalore"): [
        {"operator": "VRL Travels", "price": 900, "duration": 10.0, "dep": "19:00", "arr": "05:00"},
        {"operator": "Paulo Travels", "price": 1100, "duration": 9.0, "dep": "20:00", "arr": "05:00"},
    ],
    ("Mumbai", "Goa"): [
        {"operator": "Paulo Travels", "price": 800, "duration": 10.0, "dep": "18:00", "arr": "04:00"},
        {"operator": "Neeta Travels", "price": 900, "duration": 9.0, "dep": "19:00", "arr": "04:00"},
    ],
    ("Goa", "Bangalore"): [
        {"operator": "VRL Travels", "price": 700, "duration": 10.0, "dep": "18:00", "arr": "04:00"},
        {"operator": "KSRTC", "price": 600, "duration": 11.0, "dep": "19:00", "arr": "06:00"},
    ],
    ("Mumbai", "Chennai"): [
        {"operator": "VRL Travels", "price": 1400, "duration": 18.0, "dep": "16:00", "arr": "10:00"},
    ],
    ("Chennai", "Bangalore"): [
        {"operator": "KSRTC", "price": 500, "duration": 6.0, "dep": "Every 2 hours", "arr": "6 hrs later"},
        {"operator": "SRS Travels", "price": 600, "duration": 5.5, "dep": "22:00", "arr": "03:30"},
    ],
    ("Mumbai", "Delhi"): [
        {"operator": "Neeta Travels", "price": 1500, "duration": 20.0, "dep": "14:00", "arr": "10:00"},
    ],
    ("Delhi", "Bangalore"): [
        {"operator": "VRL Travels", "price": 2500, "duration": 36.0, "dep": "10:00", "arr": "22:00"},
    ],
}

# Train routes
TRAIN_ROUTES = {
    ("Mumbai", "Bangalore"): [
        {"operator": "Udyan Express", "price": 800, "duration": 24.0, "dep": "08:05", "arr": "08:05"},
        {"operator": "Chalukya Express", "price": 750, "duration": 25.0, "dep": "17:15", "arr": "18:15"},
    ],
    ("Mumbai", "Hyderabad"): [
        {"operator": "Hussainsagar Express", "price": 600, "duration": 14.0, "dep": "21:50", "arr": "11:50"},
    ],
    ("Hyderabad", "Bangalore"): [
        {"operator": "Rajdhani Express", "price": 500, "duration": 11.0, "dep": "18:45", "arr": "05:45"},
        {"operator": "Kacheguda Express", "price": 400, "duration": 12.0, "dep": "20:00", "arr": "08:00"},
    ],
    ("Mumbai", "Delhi"): [
        {"operator": "Rajdhani Express", "price": 1500, "duration": 16.0, "dep": "17:00", "arr": "09:00"},
        {"operator": "Duronto Express", "price": 1800, "duration": 15.0, "dep": "23:00", "arr": "14:00"},
    ],
    ("Delhi", "Bangalore"): [
        {"operator": "Rajdhani Express", "price": 2200, "duration": 34.0, "dep": "20:50", "arr": "06:50"},
        {"operator": "Karnataka Express", "price": 1000, "duration": 40.0, "dep": "21:30", "arr": "13:30"},
    ],
    ("Mumbai", "Chennai"): [
        {"operator": "Chennai Express", "price": 900, "duration": 26.0, "dep": "14:00", "arr": "16:00"},
    ],
    ("Chennai", "Bangalore"): [
        {"operator": "Shatabdi Express", "price": 500, "duration": 5.0, "dep": "06:00", "arr": "11:00"},
        {"operator": "Brindavan Express", "price": 300, "duration": 6.0, "dep": "07:30", "arr": "13:30"},
    ],
    ("Mumbai", "Pune"): [
        {"operator": "Deccan Queen", "price": 200, "duration": 3.0, "dep": "07:15", "arr": "10:15"},
        {"operator": "Indrayani Express", "price": 150, "duration": 3.5, "dep": "06:40", "arr": "10:10"},
    ],
    ("Pune", "Bangalore"): [
        {"operator": "Siddheshwar Express", "price": 600, "duration": 18.0, "dep": "20:45", "arr": "14:45"},
    ],
}

def normalize_city(city: str) -> str:
    """Normalize city name for matching"""
    city = city.strip().title()
    # Handle common variations
    variations = {
        "Bengaluru": "Bangalore",
        "Bengalore": "Bangalore",
        "Bombay": "Mumbai",
        "Calcutta": "Kolkata",
        "Madras": "Chennai",
    }
    return variations.get(city, city)

def get_route_key(from_city: str, to_city: str) -> tuple:
    """Get normalized route key"""
    return (normalize_city(from_city), normalize_city(to_city))

def get_reverse_route_key(from_city: str, to_city: str) -> tuple:
    """Get reverse route key"""
    return (normalize_city(to_city), normalize_city(from_city))

def simulate_disruptions(flights: list[TravelOption], disruption_chance: float = 0.3) -> list[TravelOption]:
    """Simulate random flight disruptions (delays and cancellations)"""
    disrupted = []
    for flight in flights:
        new_flight = TravelOption(
            mode=flight.mode,
            from_city=flight.from_city,
            to_city=flight.to_city,
            price=flight.price,
            duration_hours=flight.duration_hours,
            departure_time=flight.departure_time,
            arrival_time=flight.arrival_time,
            operator=flight.operator,
            status=flight.status,
            delay_hours=flight.delay_hours
        )
        
        if random.random() < disruption_chance:
            if random.random() < 0.3:  # 30% of disruptions are cancellations
                new_flight.status = "cancelled"
            else:  # 70% are delays
                new_flight.status = "delayed"
                new_flight.delay_hours = random.choice([1.0, 2.0, 3.0, 4.0, 5.0])
        disrupted.append(new_flight)
    return disrupted

def get_flights(from_city: str, to_city: str, with_disruptions: bool = True) -> list[TravelOption]:
    """Get available flights between two cities"""
    route_key = get_route_key(from_city, to_city)
    reverse_key = get_reverse_route_key(from_city, to_city)
    
    # Check direct route
    routes = FLIGHT_ROUTES.get(route_key, [])
    if not routes:
        # Check reverse route (flights usually go both ways)
        routes = FLIGHT_ROUTES.get(reverse_key, [])
    
    flights = []
    for r in routes:
        flights.append(TravelOption(
            mode="flight",
            from_city=normalize_city(from_city),
            to_city=normalize_city(to_city),
            price=r["price"],
            duration_hours=r["duration"],
            departure_time=r["dep"],
            arrival_time=r["arr"],
            operator=r["operator"],
            status="available"
        ))
    
    if with_disruptions and flights:
        flights = simulate_disruptions(flights)
    
    return flights

def get_buses(from_city: str, to_city: str) -> list[TravelOption]:
    """Get available buses between two cities"""
    route_key = get_route_key(from_city, to_city)
    reverse_key = get_reverse_route_key(from_city, to_city)
    
    routes = BUS_ROUTES.get(route_key, [])
    if not routes:
        routes = BUS_ROUTES.get(reverse_key, [])
    
    buses = []
    for r in routes:
        buses.append(TravelOption(
            mode="bus",
            from_city=normalize_city(from_city),
            to_city=normalize_city(to_city),
            price=r["price"],
            duration_hours=r["duration"],
            departure_time=r["dep"],
            arrival_time=r["arr"],
            operator=r["operator"],
            status="available"
        ))
    return buses

def get_trains(from_city: str, to_city: str) -> list[TravelOption]:
    """Get available trains between two cities"""
    route_key = get_route_key(from_city, to_city)
    reverse_key = get_reverse_route_key(from_city, to_city)
    
    routes = TRAIN_ROUTES.get(route_key, [])
    if not routes:
        routes = TRAIN_ROUTES.get(reverse_key, [])
    
    trains = []
    for r in routes:
        trains.append(TravelOption(
            mode="train",
            from_city=normalize_city(from_city),
            to_city=normalize_city(to_city),
            price=r["price"],
            duration_hours=r["duration"],
            departure_time=r["dep"],
            arrival_time=r["arr"],
            operator=r["operator"],
            status="available"
        ))
    return trains

def get_all_options(from_city: str, to_city: str, with_disruptions: bool = True) -> dict:
    """Get all travel options between two cities"""
    return {
        "flights": get_flights(from_city, to_city, with_disruptions),
        "buses": get_buses(from_city, to_city),
        "trains": get_trains(from_city, to_city)
    }

def get_connecting_cities(from_city: str, to_city: str) -> list[str]:
    """
    Get potential connecting cities for multi-leg journeys.
    Returns cities sorted by:
      1. Minimum total price (primary - higher priority)
      2. Minimum total duration (secondary)
    """
    from_city = normalize_city(from_city)
    to_city = normalize_city(to_city)
    
    # Find cities that have routes from source and to destination
    connecting_with_costs = []
    all_cities = set(CITIES)
    all_cities.discard(from_city)
    all_cities.discard(to_city)
    
    for city in all_cities:
        # Get all options from source to this city
        first_leg_options = (
            get_flights(from_city, city, False) + 
            get_buses(from_city, city) + 
            get_trains(from_city, city)
        )
        # Get all options from this city to destination
        second_leg_options = (
            get_flights(city, to_city, False) + 
            get_buses(city, to_city) + 
            get_trains(city, to_city)
        )
        
        if first_leg_options and second_leg_options:
            # Find minimum price for each leg
            min_first_leg_price = min(opt.price for opt in first_leg_options)
            min_second_leg_price = min(opt.price for opt in second_leg_options)
            total_min_price = min_first_leg_price + min_second_leg_price
            
            # Find minimum duration for each leg
            min_first_leg_duration = min(opt.duration_hours for opt in first_leg_options)
            min_second_leg_duration = min(opt.duration_hours for opt in second_leg_options)
            total_min_duration = min_first_leg_duration + min_second_leg_duration
            
            connecting_with_costs.append({
                "city": city,
                "min_price": total_min_price,
                "min_duration": total_min_duration
            })
    
    # Sort by price (primary), then by duration (secondary)
    connecting_with_costs.sort(key=lambda x: (x["min_price"], x["min_duration"]))
    
    return [item["city"] for item in connecting_with_costs]

