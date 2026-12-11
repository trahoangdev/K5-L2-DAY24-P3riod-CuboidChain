import csv
from pathlib import Path
import tempfile
import unittest

from scripts.final_submission_report import validate_qc_evidence


class FinalSubmissionEvidenceTest(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.out=Path(self.temp.name)
        (self.out/'snapshots').mkdir()
        self.write('schedule_r2.csv',[dict(lat='L1',frames='s01f00',T='A',K1='B',K2='C')])
        self.write('snapshots/r2_L1_K2.csv',[dict(frame='s01f00',id='1',**{'class':'Car'},x='10',y='0',z='0',l='4',w='2',h='1.5',yaw='0',occluded='0')])
        self.sample=dict(qc_id='Q1',lat='L1',frame='s01f00',box_id='1',**{'class':'Car'},dist_m='10.00',dung_sai='dat',ma_loi='',muc='',rule_id='R-01',ambiguous_pending='no',ghi_chu='review recorded')
        self.write('qc5.csv',[self.sample])
        self.scan=dict(lat='L1',frame='s01f00',bang_chung='camera scan recorded',nguoi_kiem='A')
        self.write('qc5-frames.csv',[self.scan])
        self.authority={'trap_frames':['s01f00']}

    def write(self,name,rows):
        with (self.out/name).open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,list(rows[0]));w.writeheader();w.writerows(rows)

    def test_valid_identity_and_evidence_pass(self):
        validate_qc_evidence(self.out,self.authority)

    def test_duplicate_object_cannot_inflate_sample(self):
        self.write('qc5.csv',[self.sample,dict(self.sample,qc_id='Q2')])
        with self.assertRaises(ValueError):validate_qc_evidence(self.out,self.authority)

    def test_changed_class_distance_or_undocumented_result_fail(self):
        for changes in [{'class':'Truck'},{'dist_m':'20.00'},{'dist_m':'nan'},{'dung_sai':'sai'},{'ghi_chu':''}]:
            with self.subTest(changes=changes):
                self.write('qc5.csv',[dict(self.sample,**changes)])
                with self.assertRaises(ValueError):validate_qc_evidence(self.out,self.authority)

    def test_scan_outside_schedule_or_without_evidence_fails(self):
        for changes in [{'frame':'s05f59'},{'bang_chung':''},{'nguoi_kiem':''}]:
            with self.subTest(changes=changes):
                self.write('qc5-frames.csv',[dict(self.scan,**changes)])
                with self.assertRaises(ValueError):validate_qc_evidence(self.out,self.authority)

    def test_difficult_frame_cannot_be_outside_schedule(self):
        with self.assertRaises(ValueError):validate_qc_evidence(self.out,{'trap_frames':['s02f00']})


if __name__=='__main__':unittest.main()
