class UserInputValidator:
    
    def validate_positive_integers(self, string_list):

        valid_numbers = [] #a empty listy that will be used to store the valid positive integers

        for value in string_list: 
            if value.isdigit(): #will loop trough the list and check if the item is a digit 
                #if it is only digit , because was a list of string will convert to integer
                number = int(value) 
                if number > 0: #only positive integer
                    valid_numbers.append(number)
        
        return valid_numbers


    def validation_message(self, string_list,valid_numbers):

        print("The validation is complete.")
        print(f"Original list of strings: {string_list}")
        print("-"*20)
        print(f"Valide positive integers: {valid_numbers}")