def output(x):
   if x <= 0:
       return 0
   else:
        return 1
   
def proc_unit1(a1,a2,w1,w2,bias):
    weighted_sum=(a1*w1)+(a2*w2)
    X=weighted_sum-bias
    S=output(X)
    return S

def Proc_UnitI(S,w3,bias):
    weightedsum=S*w3
    X=weightedsum-bias
    S1=output(X)
    return S1

for a1 in range(2):
    for a2 in range(2):
        S = proc_unit1(a1,a2,1,1,0)
        S1=Proc_UnitI(S,-1,-1)
        print("a1: "+ str(a1) + " a2: "+ str(a2) + " s: " + str(S1))