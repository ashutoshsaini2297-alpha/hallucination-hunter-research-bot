import csv,unittest
from pathlib import Path
class AuditTests(unittest.TestCase):
 def test_audit_register_schema(self):
  with Path('claim_audit.csv').open(newline='') as f: rows=list(csv.DictReader(f))
  self.assertTrue(rows)
  for c in ['generated_claim','source_cited','status','risk_level','reviewer_rationale']: self.assertIn(c,rows[0])
 def test_method_has_status_taxonomy(self):
  s=Path('claim_audit_method.md').read_text().lower()
  for term in ['supported','unsupported','contradicted','unverifiable']: self.assertIn(term,s)
if __name__=='__main__': unittest.main()
