#validacion basica de contraseña (limite de caracteres 8 y escribir obligatoriamente un !)

contraseña = input("escribe tu contraseña: ")
largo = len(contraseña)
if len(contraseña) >= 8 and ("!") in contraseña:
    print("La contraseña cumple con los requisitos minimos!");
elif len(contraseña) < 8:
    print(f"la contraseña no cumple con los caracteres minimos solo tiene {largo} tiene q tener minimo 8")

else: print("la contraseña necesita un !")