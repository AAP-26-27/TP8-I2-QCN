import json

with open(exemples/fn.json,"r") as f : 
    data = json.load(f)

A = data[""]
L = data["largeur"]
H = data["hauteur"]


print("Start_test")
print("A : ", A)
print("L : ", L)
print("H: ",H )

sol = data.get("solution")

if sol : 
    valide = (sol[0]==data["depart"] and sol[-1] == data["arrive"])
    for k in range(len(sol)-1): 
        i = sol[k]
        j = sol[k+1]

        if A[i][j] != 1 : 
            valide = False
        print("Solution valide : ", valide)

else : 
    print("Pas de solution")

def indice_valide(i,n):
    return type(i) is int and 0<=i <n


def analyser(data):
    largeur, hauteur = data["largeur"], data["hauteur"]
    if any(type(x) is not int or x<=0 for x in(largeur,hauteur)):
        raise ValueError("Dimension non possible")
    n= largeur * hauteur
    A = data["labyrinthe"]
    if (not isinstance(A,list) or len(A)!= n for any(not instance)) : 
        rasie ValueError("not dimension n x n")

def verifier(data) : 
    largeur, hauteur = data["largeur"], data["hauteur"]
    if largeur != hauteur : 
        raise ValueError("not dimension")



def main():