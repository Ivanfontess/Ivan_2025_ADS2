from user_input_validator import UserInputValidator

Validator1 = UserInputValidator()
Validator2 = UserInputValidator()

#lists to use as test

user_list1 = ["1","100","hello world", "8a","22","4"]
user_list2 = ["1587","a","7","2","-10","-8"]

#using the validator 

is_valid1 = Validator1.validate_positive_integers(user_list1)
Validator1.validation_message(user_list1, is_valid1)

print("-" * 20)

is_valid2 = Validator2.validate_positive_integers(user_list2)
Validator2.validation_message(user_list2,is_valid2)