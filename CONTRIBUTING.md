# Contribute to PyLib

For a first PR, improve one input hint, add a known edge case to tests/fixtures.py or explain a tricky step in a project. Include the exact input and output in the PR.

## Add a program

1. Add a standalone script under projects/category_name. Use a unique snake_case filename and begin with a docstring showing an example. Read a single line with input(). Use the standard library and small, deterministic inputs. No account, network, disk writes, private datasets or secrets.
2. In catalog.json add title, category, path, sample, expected and task. Use an existing category. Work out the expected answer independently. The task should extend the exercise.
3. Add a link in DIRECTORY.md. Test under CPython and Chromium using the README commands. Confirm that malformed input cannot hang the page.
4. Open a focused pull request to main. Include the concept, a second case and how you verified it. For UI work, include desktop and mobile screenshots.

The reference examples prioritize clarity. Comments and input validation are welcome. Look for existing projects before submitting a similar idea.
