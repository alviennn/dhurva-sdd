# CSV baseline

The public entry point is `export_rows` in `export_csv.py`. Its existing caller supplies an ordered iterable of date/label tuples and expects a CSV string including a header and CRLF line endings. The fixture uses ISO calendar dates supplied by the caller. The change adds optional start/end arguments to this contract. This example has no UI, database or authentication surface.

From the example directory run `python -m unittest test_export.ExportTests.test_existing_consumer` to check compatibility independently of the period-filter tests.
