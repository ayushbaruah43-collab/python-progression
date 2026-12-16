# Python Progression

20 small, runnable Python files that take you from first steps to advanced
language features. Standard library only; Python 3.10+ recommended.

## Roadmap

| # | File | Concepts |
|---|------|----------|
| **Basic** | | |
| 01 | `basic/01_variables_and_types.py` | variables, types, arithmetic, f-strings |
| 02 | `basic/02_control_flow.py` | if/elif/else, for, while, break/continue |
| 03 | `basic/03_functions.py` | defaults, `*args`/`**kwargs`, recursion, lambda |
| 04 | `basic/04_lists_tuples_sets.py` | sequences, slicing, set algebra |
| 05 | `basic/05_dicts_and_strings.py` | dicts, word counting, string methods |
| 06 | `basic/06_file_io.py` | reading/writing files with `with` |
| 07 | `basic/07_error_handling.py` | try/except/else/finally, raising |
| **Intermediate** | | |
| 08 | `intermediate/08_classes_and_oop.py` | classes, properties, dunder methods |
| 09 | `intermediate/09_inheritance_dataclasses.py` | ABCs, polymorphism, dataclasses |
| 10 | `intermediate/10_comprehensions_generators.py` | comprehensions, generators, itertools |
| 11 | `intermediate/11_decorators_closures.py` | closures, decorators, decorator factories |
| 12 | `intermediate/12_json_csv_pathlib.py` | json, csv, pathlib |
| 13 | `intermediate/13_regex_datetime.py` | regex, datetime, collections |
| 14 | `intermediate/14_unit_testing.py` | unittest, subTests, mocking |
| **Advanced** | | |
| 15 | `advanced/15_context_managers_iterators.py` | context managers, iterator protocol |
| 16 | `advanced/16_descriptors_metaclasses.py` | descriptors, `__slots__`, metaclasses |
| 17 | `advanced/17_asyncio.py` | async/await, gather, queues, timeouts |
| 18 | `advanced/18_threads_and_processes.py` | threads, locks, process pools |
| 19 | `advanced/19_typing_protocols_generics.py` | Protocol, Generic, TypedDict |
| 20 | `advanced/20_capstone_task_manager.py` | CLI app combining everything |

## Usage

```bash
python basic/01_variables_and_types.py   # run any file
python run_all.py                        # run all examples (except the CLI capstone)
python intermediate/14_unit_testing.py   # run the tests
python advanced/20_capstone_task_manager.py add "Learn Python" --priority 1
python advanced/20_capstone_task_manager.py list
```

## Publish to GitHub

```bash
gh repo create python-progression --public --source=. --push
# or: create an empty repo on github.com, then
git remote add origin https://github.com/<you>/python-progression.git
git push -u origin main
```

Released under the MIT License.
