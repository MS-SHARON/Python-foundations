# ================================================================================
# ASSIGNMENT 1: SMART SECURITY SYSTEM
# ================================================================================
# Access is granted only if (has_keycard AND knows_password) OR is_admin is True
# Logical operators used: AND (and), OR (or)

print("\n" + "="*60)
print("SMART SECURITY SYSTEM")
print("="*60)

# Create variables
has_keycard = True
knows_password = False
is_admin = True

# Display current status
print(f"\nSecurity Check Status:")
print(f"   - Has Keycard: {has_keycard}")
print(f"   - Knows Password: {knows_password}")
print(f"   - Is Administrator: {is_admin}")

# LOGIC: Access allowed if (has_keycard AND knows_password) OR is_admin
if (has_keycard and knows_password) or is_admin:
    print("\nACCESS GRANTED!")
    print("You may enter the secure facility.")
    
    # Explain which condition was met
    if is_admin:
        print("Reason: You are an administrator.")
    elif has_keycard and knows_password:
        print("Reason: You have both keycard AND password.")
else:
    print("\nACCESS DENIED!")
    print("You do not have sufficient permissions.")
    print("\nRequirements:")
    print("- Have keycard AND know password, OR")
    print("- Be an administrator")
    
    # Explain why access was denied
    if not has_keycard:
        print("Missing keycard")
    if not knows_password:
        print("Missing password")
    if not is_admin:
        print("Not an administrator")

# Test different combinations (optional demonstration)
print("\n" + "-"*40)
print("Testing all possible combinations:")
print("-"*40)

test_cases = [
    (False, False, False, "No credentials"),
    (True, False, False, "Only keycard"),
    (False, True, False, "Only password"),
    (True, True, False, "Keycard AND password"),
    (False, False, True, "Only admin"),
    (True, False, True, "Keycard + admin"),
    (False, True, True, "Password + admin"),
    (True, True, True, "All credentials")
]

for keycard, password, admin, description in test_cases:
    if (keycard and password) or admin:
        result = "GRANTED"
    else:
        result = "DENIED"
    print(f"{result} - {description}: (Keycard={keycard}, Password={password}, Admin={admin})")


# ================================================================================
# ASSIGNMENT 2: ONLINE SHOPPING CHECKER
# ================================================================================
# Checkout allowed only if items in cart AND payment is successful
# Logical operator used: AND (and)

print("\n" + "="*60)
print("ONLINE SHOPPING CHECKER")
print("="*60)

# Get user input for simulation
print("\n Welcome to the Online Shopping Checkout System")
print("-"*40)

# In a real program, you'd use input(), but for demonstration we'll use variables
items_in_cart = 3
payment_successful = True

print(f"Items in cart: {items_in_cart}")
print(f"Payment status: {'Successful' if payment_successful else 'Failed'}")

# LOGIC: Checkout allowed only if items_in_cart > 0 AND payment_successful is True
if items_in_cart > 0 and payment_successful:
    print("\n✅ CHECKOUT SUCCESSFUL!")
    print(f"   Your order of {items_in_cart} item(s) has been processed.")
    print("   Thank you for shopping with us!")
else:
    print("\n❌ CHECKOUT FAILED!")
    print("   Unable to complete your purchase due to the following reasons:")
    
    if items_in_cart <= 0:
        print(f"   • Your cart is empty (found {items_in_cart} items)")
    if not payment_successful:
        print("   • Payment was not successful")
    
    print("\n   Please fix the issues above and try again.")

# Test different scenarios
print("\n" + "-"*40)
print("Testing different checkout scenarios:")
print("-"*40)

test_scenarios = [
    (0, False, "Empty cart + Failed payment"),
    (0, True, "Empty cart + Successful payment"),
    (3, False, "Items in cart + Failed payment"),
    (3, True, "Items in cart + Successful payment ✓")
]

for items, payment, description in test_scenarios:
    if items > 0 and payment:
        result = "✅ CHECKOUT SUCCESS"
    else:
        result = "❌ CHECKOUT FAILED"
    print(f"{result} - {description}")


# ================================================================================
# ASSIGNMENT 3: TRAFFIC LIGHT SIMULATOR
# ================================================================================
#  Use if/elif/else to determine driver action based on light color
# Control structure used: if-elif-else chain

print("\n" + "="*60)
print("TRAFFIC LIGHT SIMULATOR")
print("="*60)

# Create variable for light color
# In a real program, you could use random.choice(['red', 'yellow', 'green'])
light_color = "yellow"  # Try changing this to "red", "yellow", or "green"

print(f"\n🚦 Current Traffic Light: {light_color.upper()}")
print("-"*40)

# LOGIC: Decision based on light color using if/elif/else
if light_color == "red":
    print("🛑 STOP!")
    print("   Action: Come to a complete stop.")
    print("   Wait for the light to turn green before proceeding.")
    print("   Do not cross the intersection.")
    
elif light_color == "yellow":
    print("⚠️ CAUTION!")
    print("   Action: Slow down and prepare to stop.")
    print("   If you are close to the intersection, proceed with caution.")
    print("   If you have time, stop before the line.")
    
elif light_color == "green":
    print("✅ GO!")
    print("   Action: You may proceed through the intersection.")
    print("   Check for any crossing pedestrians or emergency vehicles.")
    print("   Maintain safe speed.")
    
else:
    print("❌ INVALID SIGNAL!")
    print("   Action: Treat as a malfunctioning traffic light.")
    print("   Stop and proceed with extreme caution.")
    print("   Yield to other vehicles as needed.")

# Demonstrate all three valid colors
print("\n" + "-"*40)
print("Traffic Light Reference Guide:")
print("-"*40)

colors = ["red", "yellow", "green"]
for color in colors:
    if color == "red":
        action = "🛑 STOP"
    elif color == "yellow":
        action = "⚠️ CAUTION"
    elif color == "green":
        action = "✅ GO"
    print(f"{color.upper():8} -> {action}")


# ================================================================================
# ASSIGNMENT 4: EXAM ELIGIBILITY CHECKER
# ================================================================================
# Student can take exam only if attendance > 75% AND fees are paid
# Logical operator used: AND (and) with numerical comparison

print("\n" + "="*60)
print("ASSIGNMENT 4: EXAM ELIGIBILITY CHECKER")
print("="*60)

# Student data (in real program, could be input from user)
student_name = "John Doe"
attendance_percentage = 82.5  # Try changing this value
fees_paid = True  # Try changing to False

print(f"\n📋 Checking eligibility for: {student_name}")
print("-"*40)
print(f"Attendance: {attendance_percentage}%")
print(f"Fees Status: {'Paid ✓' if fees_paid else 'Unpaid ✗'}")

# LOGIC: Eligible only if attendance > 75% AND fees_paid is True
if attendance_percentage > 75 and fees_paid:
    print("\n✅ ELIGIBLE FOR EXAM!")
    print(f"   {student_name} may take the examination.")
    print("\n   Requirements met:")
    print(f"   • Attendance: {attendance_percentage}% (Required: >75%) ✓")
    print(f"   • Fees: {'Paid' if fees_paid else 'Unpaid'} ✓")
else:
    print("\n❌ NOT ELIGIBLE FOR EXAM!")
    print(f"   {student_name} cannot take the examination.")
    print("\n   Missing requirements:")
    
    if attendance_percentage <= 75:
        shortage = 75 - attendance_percentage
        print(f"   • Attendance: {attendance_percentage}% (Need >75%)")
        print(f"     → Short by {shortage:.1f}%")
    
    if not fees_paid:
        print("   • Fees: Unpaid")
        print("     → Please clear all dues before the exam")
    
    print("\n   Please meet all requirements to become eligible.")

# Test multiple scenarios
print("\n" + "-"*40)
print("Testing different student scenarios:")
print("-"*40)

test_students = [
    ("Alice", 90, True, "High attendance, fees paid"),
    ("Bob", 70, True, "Low attendance, fees paid"),
    ("Charlie", 80, False, "Good attendance, fees unpaid"),
    ("David", 60, False, "Low attendance, fees unpaid")
]

for name, attendance, fees, description in test_students:
    if attendance > 75 and fees:
        result = "✅ ELIGIBLE"
    else:
        result = "❌ NOT ELIGIBLE"
    print(f"{result} - {description} ({attendance}%, {'Paid' if fees else 'Unpaid'})")


# ================================================================================
# ASSIGNMENT 5:WEATHER DECISION MAKER
# ================================================================================
# Description: Combine multiple conditions (sunny, windy, raining) to decide outdoor activity
# Logical operators used: AND (and), OR (or), NOT (not)

print("\n" + "="*60)
print("WEATHER DECISION MAKER")
print("="*60)

# Weather conditions (in real program, could be input or API data)
is_sunny = True
is_windy = False
is_raining = False

print(f"\n🌤️ Current Weather Conditions:")
print("-"*40)
print(f"☀️ Sunny: {is_sunny}")
print(f"💨 Windy: {is_windy}")
print(f"🌧️ Raining: {is_raining}")

print("\n📋 RECOMMENDATION:")
print("-"*40)

# LOGIC: Complex decision tree using multiple logical operators
if is_raining:
    print("❌ STAY HOME!")
    print("   • It's raining outside - not suitable for outdoor activities.")
    print("   • If you must go out, CARRY AN UMBRELLA.")
    print("   • Wear waterproof clothing.")
    print("   • Consider indoor activities like reading or watching movies.")
    
elif is_sunny and is_windy:
    print("✅ PERFECT FOR OUTDOOR ACTIVITIES!")
    print("   • Sunny and breezy - ideal weather conditions!")
    print("   • Great for: flying kites, picnics, beach visits, sports")
    print("   • Recommendations:")
    print("     - Wear light, breathable clothing")
    print("     - Apply sunscreen (SPF 30+)")
    print("     - Stay hydrated")
    print("     - Secure loose items that might blow away")
    
elif is_sunny and not is_windy:
    print("👍 GOOD FOR GOING OUTSIDE!")
    print("   • It's sunny and calm - pleasant weather.")
    print("   • Suitable for: walks, jogging, outdoor dining")
    print("   • Recommendations:")
    print("     - Wear sunscreen and sunglasses")
    print("     - Bring a hat for shade")
    print("     - Take water to stay hydrated")
    print("     - Seek shade during peak sun hours")
    
elif not is_sunny and is_windy:
    print("⚠️ BE CAUTIOUS OUTSIDE!")
    print("   • It's windy but not raining - weather is challenging.")
    print("   • Recommendations:")
    print("     - Wear wind-resistant jacket")
    print("     - Avoid loose clothing or accessories")
    print("     - Be careful of flying debris")
    print("     - Consider indoor alternatives if possible")
    print("   • Still okay for: brief walks, commuting")
    
else:  # not sunny, not windy, not raining (cloudy/overcast)
    print("😐 NEUTRAL CONDITIONS")
    print("   • It's cloudy/overcast - not ideal but acceptable.")
    print("   • You can go outside, but it might be gloomy.")
    print("   • Recommendations:")
    print("     - Carry a light jacket just in case")
    print("     - Good for: errands, commuting, short walks")
    print("     - Consider indoor activities for longer periods")

# Display decision table
print("\n" + "-"*40)
print("Weather Decision Reference Table:")
print("-"*40)

weather_scenarios = [
    (True, False, False, "Sunny, calm"),
    (True, True, False, "Sunny, windy"),
    (False, True, False, "Cloudy, windy"),
    (False, False, False, "Cloudy, calm"),
    (True, False, True, "Sunny, raining"),
    (False, False, True, "Raining"),
]

for sunny, windy, raining, description in weather_scenarios:
    if raining:
        decision = "STAY HOME + Umbrella"
    elif sunny and windy:
        decision = "GO OUT (Perfect!)"
    elif sunny and not windy:
        decision = "GO OUT (Good)"
    elif not sunny and windy:
        decision = "CAUTION (Windy)"
    else:
        decision = "GO OUT (Acceptable)"
    print(f"{description:20} -> {decision}")


# ================================================================================
# PROGRAM SUMMARY
# ================================================================================
print("\n" + "="*60)
print("PROGRAM SUMMARY")
print("="*60)
print("""
This program demonstrated 5 key logical decision-making concepts:

1. SMART SECURITY SYSTEM
   - Logical operators: AND (and), OR (or)
   - Use case: Access control systems

2. ONLINE SHOPPING CHECKER  
   - Logical operator: AND (and)
   - Use case: E-commerce checkout validation

3. TRAFFIC LIGHT SIMULATOR
   - Control structure: if-elif-else
   - Use case: State machines, rule-based systems

4. EXAM ELIGIBILITY CHECKER
   - Logical operator: AND (and) with > comparison
   - Use case: Academic rule validation

5. WEATHER DECISION MAKER
   - Multiple conditions combined with logical operators
   - Use case: Advisory/Recommendation systems

Each assignment shows how to use conditional logic to make decisions
based on different inputs and requirements.
""")

print("\n✅ Program execution completed!")
print("   Try modifying the variable values to see different outcomes!\n")