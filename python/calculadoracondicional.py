print("=======================")
print("     MI CALCULADORA    ")
print("=======================")
while True:
    print("")
    print("¿Que operacion deceas realizar?")
    print("1.suma")  
    print("2.resta")
    print("3.multiplicacion")
    print("4.divicion")
    print("5.potenciacion")
    print("6.radicacion")
    print("7.salir")
    print("----------------------")

    opcion = input("elige una opcion:")

    if opcion == "1":
        num1 = input("ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero: ")
        num2 = int(num2)
        print("el resultado de la suma;",num1+num2 )
    elif opcion == "2":
        num1 = input("ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero: ")
        num2 = int(num2)
        print("el resultado de la resta;",num1-num2 )
    elif opcion == "3":
        num1 = input("ingresa el primer numero ")
        num1 = int(num1)        
        num2 = input("ingresa el segundo numero") 
        num2 = int(num2)
        print("el resultado de la multiplicacion;",num1*num2)
    elif opcion == "4":
        num1 = input("ingresa el primer numero")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero")
        num2 = int(num2)
        print("el resultado de la divicion;",num1/num2)
    elif opcion == "5":
        num1 = input("ingresa el primer numero")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero")
        num2 = int(num2)
        print("el resultado de la potencia;",num1**num2)
    elif opcion == "6":
        num1 = input("ingresa el primer numero")
        num1= int(num1)
        num2 = input("ingresa el segundo numero")
        num2 = int(num2)
        print("el resultado de la radicacion;",num1**(1/num2))
    
    elif opcion == "7":
        print("¡gracias por usar la calculadora¡")
        break    

    else:
        print("opcion incorecta.Intenta de nuevo")

    print("============================")
    print("      HASTA PRONTO          ")
    print("===========================")




















