import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import extract_minutes
class MinutesMateTests(unittest.TestCase):
 def test_action_owner_and_date(self):
  r=extract_minutes("Ada: Send the proposal by 2026-12-20")
  self.assertEqual(r["action_items"][0]["owner"],"Ada"); self.assertEqual(r["action_items"][0]["due_date"],"2026-12-20")
 def test_decisions(self): self.assertEqual(len(extract_minutes("We decided to launch next week.")["decisions"]),1)
 def test_blank_transcript(self): self.assertEqual(extract_minutes("")["action_count"],0)
