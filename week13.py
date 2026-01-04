import requests

def fetch_api_test():
    try:
        response = requests.get("https://api.agify.io?name=test", timeout=5)
        response.raise_for_status()  
        return response.json()
    except requests.exceptions.RequestException:
        print("❌ Network or API error. Continuing without API data.")
        return None

def calculate_bmi(weight, height_cm):
    height_m = height_cm / 100
    return weight / (height_m ** 2)

def main():
    print("⚖️ BMI & Healthy Weight Advisor")

    try:
        height = float(input("Enter your height (cm): "))
        weight = float(input("Enter your weight (kg): "))
        if height <= 0 or weight <= 0:
            raise ValueError
    except ValueError:
        print("❌ Invalid input. Please enter positive numbers.")
        return

    api_data = fetch_api_test()
    if api_data:
        print(f"🌐 Fetched sample API data: {api_data}")

    bmi = calculate_bmi(weight, height)
    healthy_min = 18.5
    healthy_max = 24.9

    height_m = height / 100
    min_healthy_weight = healthy_min * (height_m ** 2)
    max_healthy_weight = healthy_max * (height_m ** 2)

    print(f"\n📊 Your BMI: {bmi:.2f}")

    if bmi < healthy_min:
        print(f"📉 You are underweight. You should gain about {min_healthy_weight - weight:.1f} kg.")
    elif bmi > healthy_max:
        print(f"📈 You are overweight. You should lose about {weight - max_healthy_weight:.1f} kg.")
    else:
        print("✅ You are in a healthy weight range. Great job!")

if __name__ == "__main__":
    main()
