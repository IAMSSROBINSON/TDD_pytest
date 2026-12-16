def alternate_case(string):
    final_string = ''
    is_capital = True
    
    for i, letter in enumerate(string):
        print("letter:", letter)
        
        if letter == " ":
            final_string += letter
        elif i == 0:
            print("first letter:", letter.upper())
            final_string += letter.upper()
            print(final_string)
            is_capital = not is_capital
            print("after change:", is_capital)
        elif not is_capital:
            final_string += letter.lower()
            is_capital = not is_capital
        elif is_capital:
            final_string += letter.upper()
            is_capital = not is_capital
            
    return final_string
    

# print(alternate_case("hello"))
# print(alternate_case("hello world"))
print(alternate_case("hello world hello world"))

        
