while True:
    edad = int(input("edad: "))
    try:
        int_edad=int(edad)
        if int_edad >= 18: 
            print("tu edad es apta para votar")
        else: 
            print("tu edad no es apta para votar")
        break
    except:
        print("introduce en valor de tipo entero")