import input_module
import request

# Accessed via VM

print("Tiempo es el mismo?")

input_tuple = input_module.user_input()
first = input_tuple[0]
second = input_tuple[1]

token = input("Enter your token: ")


request.get_request(token, first, second)
