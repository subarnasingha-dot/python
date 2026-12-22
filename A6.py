print("=== Smart school day planner ===")
print("Answer 3 quick questions and I will plan you day!\n")

day = input("what day is it? (monday to sunday): ").strip().capitalize()
weather = input("what is the weather? (sunny / rainy / cloudy): ").strip().capitalize()
homework = input("Is your homework done? (yes / no ): ").strip().capitalize()

print()
print(f"=== Your plan for {day} ===")
print(" " * 35)


if day in ("saturday", "sunday"):
      print ("Weekend - enjoy  your free time!")
elif day == "Monday"

      print("First day of the week.")
elif day == "friday"

    print("Last school day")
    print("Regular school day")

else:
    print("Day not recognised")


if weather ==  "sunny" and homework == "yes"
   print("go to the park")

if weather == "rainy" or weather == "cloudy"
   print("Pack your umbrella")

if not (homework == "yes")
   print("Finish it")
   
if weather == "rainy" and not (homework == "yes")
  print("Stay in, finish homework ")
elif weather == "sunny" and homework == "yes" and not (day in ("Saturday", "Sunday")):
       print("All set for a great school day")
elif day in ("saturday", "sunday") and weather == "sunny"
     print("head outside and have fun!")
else:
    print("you have got this!")

print()
print("plan complete! Have a wonderful day!")




