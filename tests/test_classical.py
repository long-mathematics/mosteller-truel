import unittest
from fractions import Fraction as F

P = (F(3,10), F(1), F(1,2))
ALL = (0,1,2)

def next_player(live, i):
    return next((i+j)%3 for j in range(1,4) if (i+j)%3 in live)

def v(live, turn, i):
    if i not in live:
        return F(0)
    if len(live)==1:
        return F(1)
    if len(live)==3:
        return ((F(3,10),F(7,10),F(0)),
                (F(3,10),F(7,10),F(0)),
                (F(99,260),F(91,260),F(70,260)))[turn][i]
    j = next(j for j in live if j!=i)
    return P[i]*(1 if turn==i else 1-P[j])/(P[i]+P[j]-P[i]*P[j])

def action(live, turn, target, i):
    miss=v(live,next_player(live,turn),i)
    if target is None:
        return miss
    rest=tuple(j for j in live if j!=target)
    return P[turn]*v(rest,next_player(rest,turn),i)+(1-P[turn])*miss

class Certificate(unittest.TestCase):
    def test_all_states_and_actions(self):
        for live in ((0,1),(0,2),(1,2),ALL):
            for turn in live:
                chosen=(None,2,1)[turn] if len(live)==3 else next(j for j in live if j!=turn)
                for i in ALL:
                    self.assertEqual(v(live,turn,i),action(live,turn,chosen,i))
                for target in [None]+[j for j in live if j!=turn]:
                    self.assertGreaterEqual(v(live,turn,turn),action(live,turn,target,turn))
    def test_initial_actions(self):
        self.assertEqual([action(ALL,0,t,0) for t in (None,1,2)], [F(3,10),F(363,1300),F(21,100)])
    def test_utility_example(self):
        vectors=((F(9,20),F(49,100),F(51,200)),(F(3,10),F(7,10),F(0)),(F(5,8),F(49,200),F(221,400)))
        truce=(F(4,5),F(0),F(17,20))
        for turn,chosen in enumerate((1,2,1)):
            def u(target,i):
                miss=vectors[(turn+1)%3][i]
                if target is None: return miss
                rest=tuple(j for j in ALL if j!=target)
                hit=truce[i] if rest==(0,2) else v(rest,next_player(rest,turn),i)
                return P[turn]*hit+(1-P[turn])*miss
            for i in ALL:
                self.assertEqual(vectors[turn][i],u(chosen,i))
            for target in [None]+[j for j in ALL if j!=turn]:
                self.assertGreaterEqual(vectors[turn][turn],u(target,turn))
        self.assertLess(P[0]+(1-P[0])*v((0,2),2,0),truce[0])
        self.assertLess(P[2]+(1-P[2])*v((0,2),0,2),truce[2])

if __name__=='__main__': unittest.main()
