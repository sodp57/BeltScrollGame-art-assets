from fit import *
def one(q):
    d,i,h,a=q; r=fit(d,i,h,range(a-6,a+7,2)); return d,i,r[0][0],r[1]
if __name__=='__main__':
    with ThreadPoolExecutor(6) as p:
        for r in p.map(one,[('attack_1',9,(127,119),-28),('attack_1',10,(116,113),-12),('smash',10,(103,112),-10),('smash',9,(114,109),-2),('mega_crush',7,(117,111),-6),('attack_1',11,(105,113),-8)]): print(r)
