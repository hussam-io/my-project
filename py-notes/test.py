print("Hello, World!")


if 7>2:
 print("hi 7")

if 2<4:
 print("corect 4>2")

x = "hosam"
y = "hello "

print(y +""+x)

#this is cmnt

#
# this is multiple cmnt
# #

print("py is langue flexible", end= " ")
print("und Dynamic typing")


print(2*10)
print("I'm" ,25,"years old")



fruits= ["orange", "banane", "apple"]

x,y,z = fruits

print(x)
print(y)
print(z)


x = "awesome"

def myfunc():
 print("py is " +x)
myfunc()

#--------------------------------------------------- data type deff var

#--- srt
k= "hello"
print(k)
print(type(x))

#--- int
kk= 22
print(kk)
print(type(kk))

#---float
kkk = 10.6
print(kkk)
print(type(kkk))

#--- complexe
kkkk = 1j
print(kkkk)
print(type(kkkk))

#--- list
x = ["apple", "banana"]
print(x,type(x))

#--- tuple
x = ("bmw", "merc", "audi")
print(x)
print(type(x))

#--- range  start 0 
x= range(40)
print(x)
print(list(x))

#--- dict
x = {"NAME ": "A" ,
     "AGE" :20}
print(x,type(x))


#--- set
x= {"mazda","porsche","honda","maseratti"}
print(x)
print(type(x))

#--- frozenset not change or add!!
x=frozenset("")

#boocle
for i in [0, 1, 2, 3]:
    print("i a pour valeur", i)


for i  in range(6):
  print("i in valeur" , i)


c = ["meta", "insta", "telegram", "facebok"]

for i in range(len(c)):
  print("i valut" , i , "et c[i] valut", c[i])


len(c)
print(len(c))


x = 1
while x<10:
  print("la valeur x est", x)

  x= x*2
print("fin")

for i in range(10):
  print("i a pour value" , i)


def compteur3():
    i = 0
    while i < 3:
        print(i)
        i = i + 1

print("bonjour")
compteur3()