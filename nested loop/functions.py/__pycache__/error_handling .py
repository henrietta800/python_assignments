# #types of errors
# for
# print(me)
# #syntax error
# # error handling
# try: " let me try this risky operation ..."

# # except:if something happens do this instead...
# Initialize an empty list for student scores
student_scores = []

print("Enter student scores one by one. (Type 'done' when you are finished)")

# Loop to continuously ask the user for scores
while True:
    user_input = input("Enter a score: ")
    
    # Check if the user wants to stop entering scores
    if user_input.lower() == 'done':
        break
    
    try:
        # Convert the input to a number and add it to the list
        score = float(user_input)
        student_scores.append(score)
    except ValueError:
        # Handle cases where the input is not a number
        print("Invalid input. Please enter a number or type 'done'.")

# Print the final result using the collected values
print("\n--- Final Results ---")
print("All student scores:", student_scores)
print(f"Total number of students: {len(student_scores)}")