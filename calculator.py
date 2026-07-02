#!/usr/bin/env python3

class color:
	RESET = "\033[0m"

	RED = "\033[91m"
	GREEN = "\033[92m"
	YELLOW = "\033[93m"
	BLUE = "\033[94m"
	MAGENTA = "\033[95m"
	CYAN = "\033[96m"
	WHITE = "\033[97m"
	
	BOLD = "\033[1m"

def add(a,b):
	return a + b
def subtract(a,b):
	return a-b
def multiply(a,b):
	return a * b
def divide(a,b):
	if b == 0:
		raise ValueError("Cannot divide by zero. ")
	return a / b
def get_number(prompt):
	while True:
		try:
			return float(input(prompt))
		except ValueError:
			print("Please enter a valid number.")

def menu():
	 print(f"""
{color.CYAN}{color.BOLD}
	TERMINAL CALCULATOR
{color.RESET}
{color.GREEN}1{color.RESET}. add
{color.GREEN}2{color.RESET}. subract
{color.GREEN}3{color.RESET}. multiply
{color.GREEN}4{color.RESET}. divide

{color.RED}5{color.RESET}. Exit
""")

while True:
	menu()

	choice = input(f"{color.YELLOW}Choose an option: > {color.RESET}")
	
	if choice == "5":
		print(f"{color.MAGENTA}Thanks for using Terminal Calculator!{color.RESET}")
		break

	if choice not in ("1", "2", "3", "4"):
		print(f"{color.RED} Invalid option.{color.RESET}")
		continue

	a = get_number(f"{color.BLUE}First number:{color.RESET} ")
	b = get_number(f"{color.BLUE}Second number:{color.RESET} ")
	try:
		if choice =="1":
			result = add(a,b)
		elif choice == "2":
			result = subtract(a,b)
		elif choice == "3":
			result = multiply(a,b)
		elif choice == "4":
			result = divide(a,b)

		print(f"\n{color.GREEN}{color.BOLD}Result:{color.RESET} {result}")
	except ValueError as e:
		print(e) 
