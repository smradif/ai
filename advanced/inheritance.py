class A:
   def method_a(self):
      print("Method A")

class B(A):
   def method_b(self):
      print("Method B")

class C(A):
   def method_c(self):
      print("Method C")

class D(B,C):
   def method_a(self):
      print("Method A (overridden)")

   def method_d(self):
       print("Method D")


a = A()
b = B()
c = C()
d = D()

print("Available methods for A")
a.method_a()

print("--------------------------")
print("Available methods for B")
b.method_a()
b.method_b()

print("--------------------------")
print("Available methods for C")
c.method_a()
c.method_c()


print("--------------------------")
print("Available methods for D")
d.method_a()
d.method_b()
d.method_c()
d.method_d()
