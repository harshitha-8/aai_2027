"""Software checks only: synthetic objects do not establish agricultural accuracy."""
import unittest
import numpy as np
from annotation_free_candidates import candidates
class CandidateChecks(unittest.TestCase):
    def test_black_image(self):
        r=candidates(np.zeros((40,40,3),dtype=np.uint8))
        self.assertEqual(r['candidate_components'],0);self.assertEqual(r['candidate_peaks'],0)
    def test_two_isolated_disks(self):
        yy,xx=np.mgrid[:64,:64];im=np.zeros((64,64,3),dtype=np.uint8)
        mask=((xx-15)**2+(yy-20)**2<=5**2)|((xx-45)**2+(yy-40)**2<=5**2)
        im[mask]=230;r=candidates(im)
        self.assertEqual(r['candidate_components'],2);self.assertEqual(r['candidate_peaks'],2)
        rr=candidates(im[:,::-1]);self.assertEqual(rr['candidate_peaks'],r['candidate_peaks'])
    def test_no_stage_or_multiplier_argument(self):
        with self.assertRaises(TypeError):candidates(np.zeros((20,20,3),dtype=np.uint8),label='Pre_Defoliation')
    def test_green_is_not_white(self):
        im=np.zeros((20,20,3),dtype=np.uint8);im[:,:,1]=230
        self.assertEqual(candidates(im)['candidate_components'],0)
if __name__=='__main__':unittest.main()
