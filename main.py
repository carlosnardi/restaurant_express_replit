import os

restaurants = ['Cantina Babbo Americo', 'Yê', 'Katsuya']

def initial_app_name():
  print("🆁🅴🆂🆃🅰🆄🆁🅰🅽🆃 🅴🆇🅿🆁🅴🆂🆂\n")

def app_options():
  print("1. Register Restaurant")
  print("2. List registered Restaurants")
  print("3. Activate Restaurant")
  print("4. Exit\n")

def exit_app():
  os.system('clear')
  print('Exiting app...')

def return_to_initial_screen():
  input("\nPress any key to return to the initial screen.")
  main()

def invalid_option():
  print('Invalid option\n')
  return_to_initial_screen()

def register_restaurant():
  print("\n-- Registering a restaurant --\n")
  restaurant_registration = input("What is the restaurant name: ")
  restaurants.append(restaurant_registration)
  print(f"\n{restaurant_registration} was successfully registered")
  return_to_initial_screen()

def restaurants_list():
  print('\n-- Listing registered restaurants --\n')
  for item in restaurants:
    print('- ' + item)
  return_to_initial_screen()

def choose_option():
  try: 
    option = int(input("Choose an option(1 to 4): "))
    if option == 1:
      register_restaurant()
    elif option == 2:
      restaurants_list()
    elif option == 3:
      print('3 was chosen')
    elif option == 4:
      exit_app()
    else: 
      invalid_option()
  except: 
    invalid_option()
    
def main():
  os.system('clear')
  initial_app_name()
  app_options()
  choose_option()
  
if __name__ == '__main__':
  main()