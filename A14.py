total_chores = 4
original_count = total_chores
print(f"You have",original_count,"chores to finish today!\n")


complete_count = 0
chores_num = 1
while chores_num <= total_chores:
   if chores_num == 1: next_chore = "Make your Bed"
   elif chores_num == 2: next_chore = "Feed the pet"
   elif chores_num == 3: next_chore = "Take out the Trash"
   else: next_chore = "Wash the dishes"


   answer = input(f"Have you finished: ", next_chore, "? (yes/no): ")


   if answer == "yes":
        completed_count += 1
        chore_num += 1
        print("Great job! Chore completed.")
else:
         print("Okay, finish it and check again!")

print("Chores remaining:", total_chores - completed_count)
print()

print("===== ALL CHORES COMPLETE! =====")
print("Great work finishing your entire checklist today!\n")
  

print("Now let's safety peek at an infinite loop...")
test_value = 0
safety_counter = 0
while test_value <= 0:
        print("this condition never changes, so this world run forever!")
        safety_counter += 1
        if safety_counter == 3:
             print("(Stopping here on purpose - a real infinite loop never stops on its own!)")
             break
             



