onLoop = True
while onLoop:
    while True:
            unit = input("\tEnter unit of temperature to convert (C|F|K): ")
            if unit in ['C', 'c', 'F', 'f', 'K', 'k']:
                break
            else:
                print('\tInvalid input. Please enter C, F, or K.')
    print('=============================================================')
    while True:
        try:
            temp = float(input("\tEnter the temperature to convert: "))
            break
        except ValueError:
            print('\tInvalid input. Please enter a numeric value.')
    match unit:
        case 'C' | 'c':
            print('=============================================================')
            print(f'\tTemperature in Celsius:    {temp} °C')
            print(f'\tTemperature in Fahrenheit: {(temp * 9.0 / 5.0) + 32.0:.2f} °F')
            print(f'\tTemperature in Kelvin:     {temp + 273.15:.2f} K')
        case 'F' | 'f':
            print('=============================================================')
            print(f'\tTemperature in Celsius:    {(temp - 32.0) * 5.0 / 9.0:.2f} °C')
            print(f'\tTemperature in Fahrenheit: {temp} °F')
            print(f'\tTemperature in Kelvin:     {(temp - 32.0) * 5.0 / 9.0 + 273.15:.2f} K')
        case 'K' | 'k':
            print('=============================================================')
            print(f'\tTemperature in Celsius:    {(temp - 273.15):.2f} °C')
            print(f'\tTemperature in Fahrenheit: {(temp - 273.15) * 9.0 / 5.0 + 32.0:.2f} °F')
            print(f'\tTemperature in Kelvin:     {temp} K')

    onLoop = input('Would you care to convert another temperature? (Y|N): ')
    while True:
        match onLoop:
            case 'Y' | 'y':
                break
            case 'N' | 'n':
                onLoop = False
                print('=============================================================')
                print('\tThank you for using this program!')
                break
            case _:
                onLoop = input('Invalid input. Please choose between (Y|N): ')
    print('=============================================================')