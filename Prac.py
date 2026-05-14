# List of favorite languages
fave_languages = ["python", "C", "Java", "Ruby"]

#  The loop is terminated by a 'break' statement
search_language = "Java"

print(f"Searching for {search_language}...")
for language in fave_languages:
    if language == search_language:
        print("Target found! I like Java.")
        break  # This terminates the loop abruptly
else:
    # This block will NOT execute because 'break' was encountered
    print("I don't like Java (Target not found).")

print("-" * 20)

# Scenario 2: The loop reaches its natural conclusion
search_language = "JavaScript"

print(f"Searching for {search_language}...")
for language in fave_languages:
    if language == search_language:
        print(f"Target found! I like {search_language}.")
        break
else:
    # This block WILL execute because the loop finished naturally
    print(f"I don't like {search_language} (Target not found).")
