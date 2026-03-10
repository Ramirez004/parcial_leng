def id(tex):
    estado = "q0"
    for c in tex:
        if estado == "q0":
            if c.isalpha():         
	   	        estado = "q1"
            else:
           	    estado = "qE"

        elif estado == "q1":
            if c.isalpha() or c.isdigit():
                estado = "q1"
            else:
                estado = "qE"
        else:
            estado = "qE"

    return estado == "q1"

with open("entrada.txt", "r") as f:
    for linea in f:
        tex = linea.strip()
        if id(tex):
            print(f"{tex} -> ACEPTA")
        else:
            print(f"{tex} -> NO ACEPTA")
