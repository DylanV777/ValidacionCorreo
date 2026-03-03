#Validacion de correo

print()
print("-----Facebook-----")
print()

while True:
    correo = input("Ingresa tu correo electronico: ")
   
    if correo.count("@") == 1 and "." in correo.split("@")[1]:
        print("Tu correo es valido")
        break
    else:
        print("Ingresa un correo valido")
        continue