def alternate_case(string):
    final_string = ''
    is_capital = True
    
    for letter in string:
        if letter == " ":
            final_string += letter
            is_capital = False
        elif is_capital:
            final_string += letter.upper()
            is_capital = False
        elif not is_capital:
            final_string += letter.lower()
            is_capital = True
    return final_string
    

print (alternate_case('hello world'))

        
