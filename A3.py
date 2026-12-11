name = input("Enter your real name, Agent: ")
gadget = input("Enter your favourite gadget: ")

agent_number = 7
speed_rating = 9.5
mission_count = 12
height_m = 1.65
is_active = True

print("Name:", name, "-> type:", type(name))
print("Gadget:", gadget, "-> type:", type(gadget))
print("Agent Number:", agent_number, "-> type:", type(agent_number))
print("Speed Rating:", speed_rating, "-> type:", type(speed_rating))
print("Mission Count:", mission_count, "-> type:", type(mission_count))
print("Height (m):", height_m, "-> type:", type(height_m))
print("Is Active:", is_active, "-> type:", type(is_active))

agent_number_text = str(agent_number)
mission_count_text = str(mission_count)




print("Agent number as text:",agent_number_text, "-> type:", type(agent_number_text))


print("Mission count as text:",mission_count_text, "-> type:", type(mission_count_text))

first_three = name[0:3]
last_letter = name[-1:]
code_name = first_three + last_letter
print("first 3 letters of name:", first_three)
print("Last letter of name:", last_letter)
print("secret code name:", code_name)

reversed_gadget = gadget[1-1]
print("reversed gadget name:", reversed-gadget)


