'Validador de CPF'

txt=input("Digite os 11 numeros do seu CPF: ")
x = txt.replace(".", "")
x = x.replace("-", "")
n1= x[0]
n1=int(n1)
n2= x[1]
n2=int(n2)
n3= x[2]
n3=int(n3)
n4= x[3]
n4=int(n4)
n5= x[4]
n5=int(n5)
n6= x[5]
n6=int(n6)
n7= x[6]
n7=int(n7)
n8= x[7]
n8=int(n8)
n9= x[8]
n9=int(n9)
total= (n1*10)+(n2*9)+(n3*8)+(n4*7)+(n5*6)+(n6*5)+(n7*4)+(n8*3)+(n9*2)
divisao=total%11
n10= x[9]
n10=int(n10)
n11= x[10]
n11=int(n11)

primeiro_verificador=None
if divisao == 0 or divisao == 1:
    if n10 == 0:
        primeiro_verificador=True
    else:
        primeiro_verificador=False
else:
    codigo_esperado=11-divisao
    if n10 ==codigo_esperado:
        primeiro_verificador=True
    else: 
        primeiro_verificador=False

segundo_total= (n1*11)+(n2*10)+(n3*9)+(n4*8)+(n5*7)+(n6*6)+(n7*5)+(n8*4)+(n9*3)+(n10*2)
segundo_divisao = segundo_total%11
segundo_verificador=None
if segundo_divisao == 0 or segundo_divisao == 1:
    if n11 == 0:
        segundo_verificador= True
    else:
        segundo_verificador=False
else:
    segundo_codigo_esperado=11-segundo_divisao
    if n11 ==segundo_codigo_esperado:
        segundo_verificador=True
    else:
        segundo_verificador=False

if primeiro_verificador and segundo_verificador:
    print("CPF valido")
else:
    print("CPF invalido")