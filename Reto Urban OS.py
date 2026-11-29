#El Canvas nos indicaba que cada parte del programa era desarrollado de forma separada es su propia branch de Github
#Así que cree estos imports para poder implementarlos
#import Cadenas as Ca
#import Grafos as Gr
#import Arboles as Ar
#import Dinamica as Di
#import Geometria as Ge


def mensaje(msg):
    print("-"*50)
    print(msg)
    input("Oprima [ENTER] para continuar")
    print("\n")
#Termina: error

def pide_texto (msg,LI,LS):
    while True:
        erro=0
        x=input(msg)
        if str(x).isalpha() and str(LI).isalpha() and str(LS).isalpha():
            if x>=LI and x<=LS:
                return x
            else:
                letrero="Error: Valor fuera de rango las letras "+str(LI)+" y "+str(LS)
                mensaje(letrero)
                erro=1
        if x.isalpha() and str(LI).isnumeric() and str(LS).isnumeric():
            if len(x)>=LI and len(x)<=LS:
                return x
            else:
                letrero="Error: Valor fuera del rango entre "+str(LI)+" y "+str(LS)
                mensaje(letrero)
                erro=1
        if erro==0:
            letrero = "Error: Valores incorrectos o de tipo numerico"
            msg = input("Indique valor correcto: ")
            mensaje(letrero) #Revisar porque el codigo solo se repite


def pide_numero(msg,LI,LS):
    while True:
        x = msg
        mensaje1 = ("Error: Valor fuera del rango entre "+str(LI)+" y "+str(LS))
        mensaje2 = ("Error: Valores incorrectos o no son números. Intente de nuevo.")
        error=0
        if str(x).isnumeric() and (str(LI).isnumeric() and str(LS).isnumeric()):
            numero = int(x)
            if numero>=LI and numero<=LS:
                return numero
            else:
                mensaje (mensaje1)
                error=1
        if error==0:
            mensaje (mensaje2)
            msg = input("Indique valor: ")


def Cadenas():
    print("Este el módulo 1")
def Grafos():
    print("Este el módulo 2")
def Arboles():
    print("Este el módulo 3")
def Dinamica():
    print("Este el módulo 4")
def Geometria():
    print("Este el módulo 5")

def menu():
    #global palabra
    print("-"*50)
    #palabra=Li.pide_texto("Escribe la palabra, frase o letras deseadas : ",5,20)
    #palabra=pide_texto("Escribe la palabra, frase o letras deseadas : ",5,20)
    while True:
        print("-"*50)
        #opcion=Li.
        
        print("-"*50)
        print("1) Análisis de Tráfico y Búsqueda (Procesamiento de Cadenas)")
        print("2) Ruteo de Emergencias (Caminos Mínimos en Grafos)")
        print("3) Infraestructura y Evacuación (Árboles y Flujo)")
        print("4) Logística Operativa (Programación Dinámica y Poda)")
        print("5) Sectorización Espacial (Geometría y Estructuras Óptimas)")
        print("6) Exit / Terminar programa")
        
        x=input("Indica la opción deseada : ")
        if x == "exit" or x == "6" or x == "Terminar programa" or x == "Salir" or x == "salir" or x == "Exit" or x == "EXIT":
            break
        opcion = pide_numero(x,1, 5)
        if opcion < 1 or opcion>5:
            letrero="Error valor fuera de rango entre 1 y 5"
            #Li.
            mensaje(letrero)
            continue
        if opcion==1:
            #palabra
            #palabra=pide_texto("Escribe la letra deseada : ",5,20)
            Cadenas()
        if opcion==2:
            print("\n")
            print("El texto es : ",palabra)
            Grafos()            
        if opcion==3:
            Arboles()  
        if opcion==4:
            Dinamica()
        if opcion==5:
            Geometria()

if __name__ == "__main__":
    #leer los datos, se que implementar, pero por el momento tenemos el menu
    datos = True
    if datos == True:
        menu()
    #Li.
    mensaje("programa terminado")