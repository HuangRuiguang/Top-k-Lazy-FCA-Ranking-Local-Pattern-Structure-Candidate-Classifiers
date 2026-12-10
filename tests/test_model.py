import unittest
import numpy as np
from src.model import LazyTopK

class DefinitionTests(unittest.TestCase):
    def test_source_class_and_opposite_consequents(self):
        m=LazyTopK().fit([[0],[0],[0],[2]],[set()]*4,[0,0,1,1])
        c=m.candidates([0],set())
        same=[r for r in c if r['lo'][0]==r['hi'][0]==0]
        self.assertEqual({r['label'] for r in same},{0,1})
        pos=next(r for r in same if r['label']==1)
        self.assertEqual((pos['tp'],pos['fp'],pos['fn'],pos['tn']),(1,2,1,0))
        self.assertAlmostEqual(pos['support'],.5)
        self.assertAlmostEqual(pos['precision'],1/3)
        self.assertAlmostEqual(pos['lift'],2/3)
        self.assertEqual(pos['fp_rate'],1.)

    def test_cached_coverage_and_alpha_denominator(self):
        m=LazyTopK().fit(np.empty((5,0)),[{'a'},{'a'},{'b'},{'b'},{'c'}],[1,0,0,0,0])
        a=m.candidates([],{'a'});b=m.candidates([],{'a'},engine='reference')
        for l,r in zip(a,b):np.testing.assert_array_equal(l['cover'],r['cover'])
        positive=next(c for c in a if c['label']==1)
        self.assertEqual(positive['fp_rate'],.25)  # fp / opposite-class population, NOT fp / coverage
        self.assertNotIn(a.index(positive),m.select(a,'alpha_weak',5))

    def test_consequent_vote_and_odd_quota(self):
        m=LazyTopK().fit([[0],[1],[2]],[set()]*3,[0,0,1])
        c=m.candidates([2],set())
        pos=next(i for i,r in enumerate(c) if r['label']==1)
        self.assertEqual(m.probability(c,[pos]),1.)
        self.assertEqual(m.select(c,'precision',1,'shared'),m.select(c,'precision',1,'per_class'))

    def test_per_class_budget_is_enforced(self):
        m=LazyTopK()
        c=[dict(label=0,precision=v) for v in [.9,.8,.7,.6]]+[dict(label=1,precision=v) for v in [.4,.3]]
        shared=m.select(c,'precision',5,'shared')
        balanced=m.select(c,'precision',5,'per_class')
        self.assertEqual(sum(c[i]['label']==1 for i in shared),1)
        self.assertEqual(sum(c[i]['label']==1 for i in balanced),2)
        self.assertEqual(len(balanced),5)
