# json-path-diff

Find which settings changed between two JSON snapshots. Requires Python 3.8+ and no packages.

~~~sh
printf '%s' '{"jobs":[1]}' > before.json
printf '%s' '{"jobs":[2,3]}' > after.json
python3 diff.py before.json after.json
# changed "/jobs/0"
# added "/jobs/1"
python3 diff.py --test
~~~

Paths use JSON Pointer escaping. Arrays compare by position. A new or removed subtree produces one line. Numeric types are compared strictly, so 1 and 1.0 differ. Values stay out of the output, but key names are visible.
