import unittest,sys,random
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'app/src/main/python'))
import one_lie as game
import samcalc_v3_3 as sc

class TestGame(unittest.TestCase):
    def test_games(self):
        rng=random.Random(116)
        for q in range(3,31):
            size=game.CAPACITY[q]
            self.assertEqual(size,sc.one_lie_capacity(q))
            numbers=range(size) if q<=10 else [0,size-1,size//2,rng.randrange(size)]
            for secret in numbers:
                for lie in range(q+1):
                    replies=''
                    while True:
                        count,value,wrong=game.turn(q,replies)
                        if count==1:break
                        self.assertLess(len(replies),q)
                        replies+='Y' if (secret<=value) != (len(replies)+1==lie) else 'N'
                    self.assertEqual((value,wrong),(secret,lie if lie<=len(replies) else 0))
