import string

A = {"a","e","f","i"}
B = {"a","b","k","n"}
C = {"e","f","n","o","w","x"}
D = {"a","d","e","o","p","t","u"}
U = set(string.ascii_lowercase)
X = (A | B) & D
Y = ((U-A) & (U-B)) - (C | D)
print(sorted(X))
print(sorted(Y))