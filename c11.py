def show_status(fuel, food, distance):
    print('\n--- SHIP STATUS ---')
    print(f'Fuel: {fuel}')
    print(f'Food: {food}')
    print(f'Distance travelled: {distance} light years')


def travel(fuel, food, distance):
    print(f'\nYou travel through space!')

    fuel = fuel - 2
    food = food - 1
    distance = distance + 10

    return fuel, food, distance


def rest(fuel, food, distance):
    print(f'\nYou take a rest.')
    print('The crew recover their energy.')

    food = food - 2

    return fuel, food, distance


def game():
    fuel = 12
    food = 10
    distance = 0
    destination = 50

    print('WELCOME TO SPACE MISSION!')
    print('Your mission is to reach a distant planet.')
    print('You need to travel 50 light years.')

    while fuel > 0 and food > 0 and distance < destination:

        show_status(fuel, food, distance)

        print('\nWhat would you like to do?')
        print('1. Travel')
        print('2. Rest')

        choice = input('Enter your choice: ')

        if choice == '1':
            fuel, food, distance = travel(fuel, food, distance)

        elif choice == '2':
            fuel, food, distance = rest(fuel, food, distance)

        else:
            print('Invalid choice! Try again.')

    print('\n--- MISSION OVER ---')

    if distance >= destination:
        print('Congratulations! You reached the planet!')
    else:
        print('Mission failed! You ran out of resources.')

game()