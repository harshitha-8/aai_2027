"""Budget/action-value invariants only; not agricultural validation."""
import unittest
import numpy as np
from run_public_routing import assign,evaluate_actions
class RoutingChecks(unittest.TestCase):
 def test_joint_action_value(self):
  a=assign('error_router',np.zeros((4,9)),(np.array([.1,.8,.3,.4]),np.array([.09,.02,.25,.39])),.75)
  self.assertEqual(a.tolist(),['T','R','T','D'])
 def test_no_refinement_when_budget_zero(self):
  a=assign('error_router',np.zeros((3,9)),(np.array([.1,.8,.3]),np.array([0.,0.,0.])),2/3,0.)
  self.assertEqual(a.tolist(),['T','D','T'])
 def test_all_matched_policies_respect_caps(self):
  q=np.random.default_rng(1).random((23,9));errors=(q[:,0],q[:,1])
  for p in ['random_routing','clipping_rule','disagreement_only','error_router']:
   a=assign(p,q,errors,.75)
   self.assertEqual(int((a!='D').sum()),18);self.assertLessEqual(int((a=='R').sum()),5)
 def test_empty_acceptance_risk_is_undefined(self):
  d=evaluate_actions(np.array(['D','D']),np.zeros(2),np.zeros(2),np.ones(2),np.array(['a','b']),'test',0.)
  self.assertIsNone(d['area_mae_pp'])
if __name__=='__main__':unittest.main()
