import torch as t 


print(t.cuda.is_available())

a = t.tensor([4,5])

b = t.tensor([4,5])

print(a + b) 

print(t.rand([4,5,6]))