from tools.train_data import TRAIN_DATABASE

def train_search(source: str, destination: str) -> str:
    """
    Search for trains between source and destination cities
    
    Args:
        source: Source city name
        destination: Destination city name
        
    Returns:
        Formatted string with train details or error message
    """
    # Normalize city names (capitalize first letter)
    source = source.strip().title()
    destination = destination.strip().title()
    
    # Filter trains matching the route
    matching_trains = [
        train for train in TRAIN_DATABASE 
        if train["source"].lower() == source.lower() and 
           train["destination"].lower() == destination.lower()
    ]
    
    if not matching_trains:
        return f"No trains found from {source} to {destination}."
    
    # Format the response
    result = f"Trains from {source} to {destination}:\n\n"
    
    for train in matching_trains:
        result += f"{train['name']} (Train #{train['train_no']})\n"
        result += f"Departure: {train['departure']} | Arrival: {train['arrival']}\n"
        result += f"Duration: {train['duration']} | Price: ₹{train['price']}\n\n"
    
    return result.strip()
