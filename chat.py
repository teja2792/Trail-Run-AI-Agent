def get_user_pref():
    try:
        distance = float(input("Enter your preferred running distance in km: "))
    except:
        distance = 5.0
    email = input("Enter your email address to receive the suggestion: ")
    return distance, email
