from trails import suggest_trail
from weather import get_weather
from chat import get_user_pref
from emailer import send_email

def run_agent():
    # Step 1: get user preference
    distance, email = get_user_pref()

    # Step 2: suggest a trail
    trail = suggest_trail(distance)

    # Step 3: get weather
    weather = get_weather()

    # Step 4: build message
    message = f"""
    Trail Suggestion for You:
    Trail: {trail['name']}
    Distance: {trail['distance_km']} km
    Shade: {trail['shade']}
    Current Weather: {weather}
    """
    print(message)

    # Step 5: send email
    send_email(email, "Your Bentonville Trail Suggestion", message)

if __name__ == "__main__":
    run_agent()
