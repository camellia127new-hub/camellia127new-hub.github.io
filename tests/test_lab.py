import unittest
import numpy as np
from engine import market, evaluate
from projects.signal.model import targets
from projects.factors.model import score
from projects.allocation.model import optimize
from projects.risk.model import tail
from projects.policy.model import train
from projects.agent.model import answer


class TestLab(unittest.TestCase):
    def test_no_future_signal(self):
        r = market()
        w = list(targets(r[:540]))
        r[539:] = .2
        np.testing.assert_allclose(w, list(targets(r[:540])))

    def test_factors(self):
        self.assertAlmostEqual(score(market()[:63]).sum(), 0)

    def test_constraints(self):
        w = optimize(market()[:252])
        self.assertAlmostEqual(w.sum(), 1)
        self.assertTrue(w.min() >= 0 and w.max() <= .12)

    def test_tail(self):
        self.assertEqual(tail(np.arange(101), .9), (90, 95))

    def test_policy(self):
        np.testing.assert_array_equal(train(np.zeros(80))[1, 0].argmax(-1), [0, 1])

    def test_citations(self):
        result = answer('Atlas Q1 Q2 revenue growth')
        self.assertAlmostEqual(result['growth'], .18)
        self.assertTrue(set(result['sources']) <= result['evidence'].keys())
        self.assertIn('status', answer('uranium'))

    def test_fees(self):
        self.assertAlmostEqual(evaluate(np.zeros((2,1)), np.ones((2,1)))['total_return'], -.0003, places=6)
