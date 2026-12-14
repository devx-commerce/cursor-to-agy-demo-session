---
name: write-tests
description: Use when the user asks to write or add unit tests for a function or module in lending/ or api/. Don't use for integration tests.
---
# Write tests for the selected code
Write unittest tests for the function or file the user names.
- Cover the happy path, one boundary value and one invalid input.
- Use realistic lending numbers (lakhs, 8 to 14% rates, 12 to 360 months).
- Put them in tests/test_<module>.py. Run `python -m unittest discover -s tests -t .` and report only failing test names.
