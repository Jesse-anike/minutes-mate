# MINUTESMATE

Meeting transcript summarizer with action owners, due dates and decisions.

# MINUTES MATE — Meeting Follow-up Assistant

MinutesMate turns raw meeting transcripts into follow-up work: action items, owners, due dates, and decisions. Its offline extractor catches common action phrasing; optional LLM mode generates a more readable summary while retaining the original transcript as the source.

## Features
- Extract lines containing action language and likely owners.
- Detect explicit dates and decision statements.
- Generate a polished summary with an OpenAI-compatible model.
- Export a JSON record that can be copied into a project tracker.

## Run
```bash
python -m unittest discover -s tests -v
python main.py extract samples/meeting.txt
python main.py summarize samples/meeting.txt --ai
```
Set `AI_API_KEY` and optionally `AI_API_BASE_URL` / `AI_MODEL` for AI summaries. Python 3.10+. Meeting notes may contain personal or confidential information; review your provider's data terms before sending transcripts to a hosted model.

Author: Anike-Moses Melie Jesse. MIT License.
