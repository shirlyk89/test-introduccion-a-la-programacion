import os
os.system
print("Bienvenido al cajero automatico\n")
opcion=True
saldo_global=1000
menu=input("Seleccione una de las siguientes opciones: \na.Consultar saldo \nb.Depositar dinero \nc.Retirar dinero \n0.Salir: ")
os.system("clear")
while  opcion:
 if (menu != "a" and "b" and "c" and 0):
   print("Opcion invalida")
 break
print("\nIngrese una opcion valida")
menu=input("Seleccione una de las siguientes opciones: \na.Consultar saldo \nb.Depositar dinero \nc.Retirar dinero \n0.Salir: ")
opcion=False

if menu == "a":                  
 def consultarSaldo(): 
  print("su saldo es de:",saldo_global)
  consultarSaldo()


elif menu == "b": 
 def depositar(): 
   monto_deposito=float(input("Ingrese el valor del deposito: "))
   if monto_deposito > 0:
    print("El valido, el valor de su deposito es de: $",monto_deposito)
    depositar()
    total= (saldo_global+monto_deposito)
    print("El monto total ahora es de: ",total)
   
elif menu == "c":
 def retirar():
   monto_retiro=float(input("Ingrese el monto a restirar: "))
   if monto_retiro > 0 and monto_retiro > 1000:
    print("Es valido, su monto a retirar es de: $",monto_retiro)
   else:
     print("El retiro supera el monto global")
total2=(saldo_global-monto_retiro)
print("El monto total ahora es de: ",total2)





  
  


