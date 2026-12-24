import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'src'))
import importlib.util
_spec=importlib.util.spec_from_file_location('core', Path(__file__).resolve().parents[1]/'src'/'asset_classification_labeling_auditor'/'core.py')
core=importlib.util.module_from_spec(_spec); _spec.loader.exec_module(core)
sys.modules['core']=core
from core import analyze
import unittest
class T(unittest.TestCase):
    def test_clean_asset(self):
        r=analyze([{"asset":"db","classification":"restricted","contains_sensitive_data":True,"owner":"x","review_due_in_days":30}])
        self.assertEqual(r["coverage_pct"],100.0); self.assertEqual(r["issues"],[])
    def test_unlabeled(self):
        r=analyze([{"asset":"drive","classification":None,"owner":"x","review_due_in_days":30}]); self.assertEqual(r["unlabeled"],["drive"])
    def test_under_classified(self):
        r=analyze([{"asset":"payroll","classification":"internal","contains_sensitive_data":True,"owner":"hr","review_due_in_days":30}])
        self.assertEqual(r["under_classified"],["payroll"])
    def test_public_nonsensitive_ok(self):
        r=analyze([{"asset":"site","classification":"public","contains_sensitive_data":False,"owner":"m","review_due_in_days":30}])
        self.assertEqual(r["clean_assets"],1)
    def test_missing_owner(self):
        r=analyze([{"asset":"a","classification":"internal","owner":"","review_due_in_days":30}])
        self.assertTrue(any(i["issue"]=="missing owner" for i in r["issues"]))
    def test_review_overdue(self):
        r=analyze([{"asset":"a","classification":"internal","owner":"x","review_due_in_days":-1}])
        self.assertTrue(any("overdue" in i["issue"] for i in r["issues"]))
    def test_bad_classification(self):
        with self.assertRaises(ValueError): analyze([{"asset":"a","classification":"top-secret-ish"}])
    def test_empty(self): self.assertEqual(analyze([])["coverage_pct"],0.0)

if __name__=='__main__': unittest.main()
