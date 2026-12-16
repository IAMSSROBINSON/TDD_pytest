def alternate_case(string):
    final_string = ''
    is_capital = True
    
    for letter in string:
        if letter == " " or not letter.isalpha():
            final_string += letter
        elif not is_capital:
            final_string += letter.lower()
            is_capital = not is_capital
        elif is_capital:
            final_string += letter.upper()
            is_capital = not is_capital
            
    return final_string
    

print(alternate_case("hello"))
print(alternate_case("hello world"))
print(alternate_case("hello world hello world"))

        
