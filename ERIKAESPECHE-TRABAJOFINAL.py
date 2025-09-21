import tkinter as tk


#FUNCION INGRESO USUARIO
def ingresar():
    if var_usuario.get() == "erikaespeche" and var_contraseña.get() == "12345":
         ventana1.destroy()  
         #FUNCION SUBTOTAL
         def subtotal():
             subtotal1= float(entradavalor1.get()) * float(entradacantidad1.get())
             subtotal2= float(entradavalor2.get()) * float(entradacantidad2.get())
             subtotal3= float(entradavalor3.get()) * float(entradacantidad3.get())
             subtotal4= float(entradavalor4.get()) * float(entradacantidad4.get())
             return var_subtotal.set(subtotal1 + subtotal2 + subtotal3 + subtotal4) 

         #FUNCION IVA
         def iva(iva=0.21):
             ivatotal1 = float(entradavalor1.get()) * iva
             ivatotal2 = float(entradavalor2.get()) * iva
             ivatotal3 = float(entradavalor3.get()) * iva
             ivatotal4 = float(entradavalor4.get()) * iva
             return var_iva.set(ivatotal1 + ivatotal2 + ivatotal3 + ivatotal4)


         #FUNCION TOTAL DE LA FACTURA
         def total_factura():
             total_factura = float(var_subtotal.get()) + float(var_iva.get())
             final = f"$ {total_factura}"
             resultadototal.config(text=final)
             

         #FUNCION LIMPIAR
         def limpio():
             entradacliente.delete(0, "end")
             entradacuit.delete(0, "end")
             entradacantidad1.delete(0, "end")
             entradacantidad2.delete(0, "end")
             entradacantidad3.delete(0, "end")
             entradacantidad4.delete(0, "end")   
             entradavalor1.delete(0, "end")
             entradavalor2.delete(0, "end")
             entradavalor3.delete(0, "end")
             entradavalor4.delete(0, "end")
             entradaproducto1.delete(0, "end")
             entradaproducto2.delete(0, "end")
             entradaproducto3.delete(0, "end")
             entradaproducto4.delete(0, "end")
    

         #FUNCION SALIR
         def salir():
             ventana.destroy()

         #CREO VENTANA
         ventana = tk.Tk()
         ventana.title("Sistema de Facturacion") 
         ventana.geometry("700x400")
         ventana.configure(background="#000000")
         ventana.resizable(0,0)

        
         #CONFIGURACION DE COLUMNAS
         ventana.columnconfigure(0, weight=3)
         ventana.columnconfigure(1, weight=0)
         ventana.columnconfigure(2, weight=4)
         ventana.columnconfigure(3, weight=3)
         ventana.columnconfigure(4, weight=3)
         ventana.columnconfigure(5, weight=3)
         ventana.columnconfigure(6, weight=3)
         
         #TITULO
         titulo = tk.Label(ventana, text="--FACTURA--", font="helvetica 12 bold", bg="#000000", fg="#ffffff")
         titulo.grid(columnspan=6)

         #CLIENTE
         cliente = tk.Label(ventana, text="Cliente:", font="verdana 10 bold", background="#000000", foreground="#ffffff")
         cliente.grid(column=0, row=1, padx=5, pady=5, sticky="W")
         entradacliente = tk.Entry(ventana, font="verdana 10", width="30")
         entradacliente.grid(column=1, row=1, padx=5, pady=5, sticky="W")
         #CUIT
         cuit = tk.Label(ventana, text="CUIT:", font="verdana 10 bold", background="#000000", foreground="#ffffff")
         cuit.grid(column=0, row=2, padx=5, pady=5, sticky="W")
         entradacuit = tk.Entry(ventana, font="verdana 10", width="30")
         entradacuit.grid(column=1, row=2, padx=5, pady=5, sticky="W")

         #ETIQUETA PRODUCTO
         producto = tk.Label(ventana, text="PRODUCTO", font="verdana 10 bold",  background="#000000", foreground="#ffffff")
         producto.grid(column=0, row=3, padx=5, pady=5)
         entradaproducto1 = tk.Entry(ventana, font="verdana 10")
         entradaproducto1.grid(column=0, row=4, padx=5, pady=5)
         entradaproducto2 = tk.Entry(ventana, font="verdana 10")
         entradaproducto2.grid(column=0, row=5, padx=5, pady=5)
         entradaproducto3 = tk.Entry(ventana, font="verdana 10")
         entradaproducto3.grid(column=0, row=6, padx=5, pady=5)
         entradaproducto4 = tk.Entry(ventana, font="verdana 10")
         entradaproducto4.grid(column=0, row=7, padx=5, pady=5)




         #ETIQUETA CANTIDAD
         cantidad = tk.Label(ventana, text="CANTIDAD", font="verdana 10 bold",  background="#000000", foreground="#ffffff")
         cantidad.grid(column=1, row=3, padx=5, pady=5)
         #CAMPO DE TEXTO PARA CANTIDAD
         entradacantidad1 = tk.Entry(ventana, font="verdana 10", width=5)
         entradacantidad1.grid(column=1, row=4, padx=5, pady=5)
         entradacantidad2 = tk.Entry(ventana, font="verdana 10", width=5)
         entradacantidad2.grid(column=1, row=5, padx=5, pady=5)
         entradacantidad3 = tk.Entry(ventana, font="verdana 10", width=5)
         entradacantidad3.grid(column=1, row=6, padx=5, pady=5)
         entradacantidad4 = tk.Entry(ventana, font="verdana 10", width=5)
         entradacantidad4.grid(column=1, row=7, padx=5, pady=5)




         #CAMPO VALOR
         valor = tk.Label(ventana, text="PRECIO U.", font="verdana 10 bold",  background="#000000", foreground="#ffffff")
         valor.grid(column=2, row=3, padx=5, pady=5)
         entradavalor1 = tk.Entry(ventana, font="verdana 10")
         entradavalor1.grid(column=2, row=4, padx=5, pady=5, sticky="W")
         entradavalor2 = tk.Entry(ventana, font="verdana 10")
         entradavalor2.grid(column=2, row=5, padx=5, pady=5, sticky="W")
         entradavalor3 = tk.Entry(ventana, font="verdana 10")
         entradavalor3.grid(column=2, row=6, padx=5, pady=5, sticky="W")
         entradavalor4 = tk.Entry(ventana, font="verdana 10")
         entradavalor4.grid(column=2, row=7, padx=5, pady=5, sticky="W")




         #VARIABLE SUBTOTAL
         var_subtotal = tk.IntVar()
         #ETIQUETA SUBTOTAL  
         etiquetasubtotal = tk.Label(ventana, text="SUBTOTAL", font="verdana 10 bold",  background="#000000", foreground="#ffffff")
         etiquetasubtotal.grid(column=1, row=8, padx=5, pady=5, sticky="E")
         #RESULTADO SUBTOTAL
         resultadosubtotal = tk.Label(ventana, textvariable=var_subtotal, font="verdana 10 bold", background="#F6F27A")
         resultadosubtotal.grid(column=2, row=8, padx=5, pady=5, sticky="W")



         #VARIABLE IVA
         var_iva = tk.IntVar()
          #ETIQUETA IVA 
         etiquetaiva = tk.Label(ventana, text="IVA 21%", font="verdana 10 bold",  background="#000000", foreground="#ffffff")
         etiquetaiva.grid(column=1, row=9, padx=5, pady=5, sticky="E")
         #RESULTADO IVA
         resultadoiva = tk.Label(ventana, textvariable=var_iva, font="verdana 10 bold", background="#F6F27A")
         resultadoiva.grid(column=2, row=9, padx=5, pady=5, sticky="W")

         #VARIABLE TOTAL
         var_total = tk.IntVar() 
         #ETIQUETA TOTAL
         etiquetatotal = tk.Label(ventana, text="TOTAL", font="verdana 10 bold",  background="#000000", foreground="#ffffff")
         etiquetatotal.grid(column=1, row=10, padx=5, pady=5, sticky="E")
         #RESULTADO TOTAL
         resultadototal = tk.Label(ventana, font="verdana 10 bold", background="#F6F27A")
         resultadototal.grid(column=2, row=10, padx=5, pady=5, sticky="W")
         
         
         #ETIQUETA ALUMNA: NOMBRE Y APELLIDO
         nombreyapellido = tk.Label(ventana, text="ALUMNA: ERIKA ESPECHE",font="helvetica 9", bg="#000000", foreground="#ffffff")
         nombreyapellido.grid(column=0, row=11)
         

         #BOTON SUBTOTAL
         btsubtotal = tk.Button(ventana, text="SubTotal", font="verdana 10",bg="#AEB6BF", width="8", command=subtotal)
         btsubtotal.grid(column=6, row=3, padx=5, pady=5, sticky="E")


         #BOTON IVA
         btiva = tk.Button(ventana, text="IVA", font="verdana 10",bg="#AEB6BF", width="8", command=iva)
         btiva.grid(column=6, row=4, padx=5, pady=5, sticky="E")



         #BOTON TOTAL
         bttotal = tk.Button(ventana, text="Total", font="verdana 10",width="8",bg="#AEB6BF", command=total_factura)
         bttotal.grid(column=6, row=5, padx=5, pady=5, sticky="E")


          #BOTON LIMPIAR
         btlimpiar = tk.Button(ventana, text="Limpiar", font="verdana 10", background="#F39C12", width=7, command=limpio)
         btlimpiar.grid(column=6, row=0, padx=5, pady=5, sticky="E")


         #BOTON SALIR
         btsalir = tk.Button(ventana, text="Salir", font="verdana 10", background="#F39C12", width=7, command=salir)
         btsalir.grid(column=6, row=1, sticky="E", padx=5, pady=5)
         
     #ETIQUETA USUARIO Y CONTRASEÑA INCORRECTOS    
    else:     
         erroretiqueta = tk.Label(ventana1, text="USUARIO O CONTRASEÑA INCORRECTO", bg="#000000", font="verdana 8 bold", foreground="red")    
         erroretiqueta.grid()
   
    
    
             
             
#-----------------VENTANA 1 USUARIO Y CONTRASEÑA-------------------------        
         


#VENTANA 1
ventana1 = tk.Tk()
ventana1.title("Acceso Sistema de Facturacion")
ventana1.geometry("400x400")
ventana1.configure(background="#000000")
ventana1.resizable(0,0)


#CONFIGURACION VENTANA 1
ventana1.columnconfigure(0, weight=3)
# ventana1.columnconfigure(1, weight=3)

#ETIQUETA ESPACIO 1
espacio1 = tk.Label(ventana1, background="#000000")
espacio1.grid(column=0, row=0)

#TITULO
tituloetiqueta = tk.Label(ventana1, text="Ingreso al Sistema", font="helvetica 25 bold ", background="#000000", foreground="#ffffff")
tituloetiqueta.grid(columnspan=2)

#ETIQUETA PARA ESPACIO 2
espacio2 = tk.Label(ventana1, background="#000000")
espacio2.grid(column=0, row=2)


#USUARIO VARIABLE
var_usuario = tk.StringVar()
#USUARIO ETIQUETA
usuarioetiqueta = tk.Label(ventana1,text="Usuario", font="helvetica 11 bold", background="#000000", foreground="#ffffff")
usuarioetiqueta.grid(column=0, row=4, padx=80, sticky="W")
#URUARIO CAMPO DE TEXTO
usuarioentrada = tk.Entry(ventana1, textvariable=var_usuario, font="helvetica 11", width=30 )
usuarioentrada.grid(column=0, row=5, padx=5, pady=5)


#CONTRASEÑA VARIABLE
var_contraseña = tk.StringVar()
#CONTRASÑA ETIQUETA
contraseñaetiqueta = tk.Label(ventana1, text="Contraseña", font="helvetica 11 bold", background="#000000", foreground="#ffffff")
contraseñaetiqueta.grid(column=0, row=6, padx=80, sticky="W")
#CONTRASEÑA CAMPO DE TEXTO
contraseñaentrada = tk.Entry(ventana1, textvariable=var_contraseña, font="helvetica 11", width=30, show="●")
contraseñaentrada.grid(column=0, row=7, padx=7, pady=7)

#BOTON
boton = tk.Button(ventana1, text="INGRESAR",font="helvetica 11 bold",border=3, background="#42b72a",foreground="#ffffff", width=26, command=ingresar)
boton.grid(columnspan=2, row=8, padx=10,pady=10, sticky="S")


ventana1.mainloop()