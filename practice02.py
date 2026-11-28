def show_greeting():
    # Get full name 
    full_name = input("Please enter your first and last name separated by a space: ")

    # 01.find(): get the index of the space character
    space_index = full_name.find(" ")

    # 02.string clicing: Extract first name and last name
    first_name = full_name[:space_index]
    last_name = full_name[space_index + 1:]

    # capitalize(): Capitalize each name
    first_name = first_name.capitalize()
    last_name = last_name.capitalize()

    # print()
    print(f"Hi {first_name} {last_name}")


show_greeting()