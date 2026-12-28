# Tests

Initial structural checks use the Python standard library: python -m unittest discover -s tests -v. Add unit tests for eligibility, evidence validity, dynamic sections, deduplication, approval hash binding, retry and state transitions; integration tests with mock adapters; rendering/layout checks; end-to-end dry runs with synthetic fixtures. Never send real applications or emails in tests.
