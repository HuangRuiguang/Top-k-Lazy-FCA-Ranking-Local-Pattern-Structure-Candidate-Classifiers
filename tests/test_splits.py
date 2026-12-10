import unittest
import numpy as np
import pandas as pd
from src.splits import split_data


class SplitTests(unittest.TestCase):
    def test_groups_disjoint_and_repeatable(self):
        x=pd.DataFrame({'a':np.repeat(np.arange(40),3)})
        y=np.repeat(np.arange(40)%2,3)
        a=split_data(x,y,3)
        b=split_data(x,y,3)
        self.assertEqual(set(np.concatenate(a)),set(range(len(x))))
        for left,right in zip(a,b): np.testing.assert_array_equal(left,right)
        for i,j in [(0,1),(0,2),(1,2)]:
            self.assertFalse(set(x.iloc[a[i]].a)&set(x.iloc[a[j]].a))
