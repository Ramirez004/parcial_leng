def movimiento(tex):
    estado = "q0" 

    for c in tex:

        if estado == "q0":
            if c.isalpha() and c not in "xX":
                estado = "q1"
            else:
                estado = "qE" 

        elif estado == "q1":
            if c == "x" or c == "X":
                estado = "q2"
            elif c == " ":
                estado = "q1_esp" 
            elif c.isalpha():
                estado = "q1"
            else:
                estado = "qE"

        elif estado == "q1_esp":
            # espacio antes de X
            if c == "x" or c == "X":
                estado = "q2"
            else:
                estado = "qE"

        elif estado == "q2":
            if c == " ":
                estado = "q2" 
            elif c.isalpha():
                estado = "q3"
            else:
                estado = "qE"

        elif estado == "q3":
            # seguimos leyendo la pieza destino
            if c.isalpha():
                estado = "q3"
            elif c.isdigit():
                estado = "q4"  # numero al final es valido
            else:
                estado = "qE"

    # acepta si termina en q3 o q4
    return estado == "q3" or estado == "q4"

with open("entrada.txt", "r") as f:
    for linea in f:
        tex = linea.strip()
        if movimiento(tex):
            print(tex, "-> ACEPTA")
        else:
            print(tex, "-> NO ACEPTA")
