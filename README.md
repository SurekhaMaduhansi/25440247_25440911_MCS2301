# MiniLang – MCS2301 Group Assignment

## Project description

MiniLang is a small expression-based programming language implemented in Python for the MCS2301 Principles of Programming Languages group assignment.

The implementation includes:
- Lexical analysis
- Recursive descent parsing
- Abstract Syntax Tree (AST) generation
- Static type checking
- Interpretation and execution
- Static and dynamic scoping

## Group members

| Group member | Index number |
|---|---:|
| M.A.D.T.Sandakelumi | 25440247 |
| R.M.D.S.M.Chandrarathna | 25440911 |

## Implemented variants

The group implemented the following assigned variants:

- **Exponentiation (`^`)** – left-associative
- **Maximum function (`max(e1, e2)`)**
- **Modulo operator (`%`)**

## Requirements

- Python 3.10 or later
- Python standard library only

No separate build or compilation step is required.

## Project structure

```text
.
├── minilang.py
├── run_tests.py
├── grammar.ebnf
├── parse_tree.txt
├── variant.txt
├── results.txt
├── minilang_kit/
│   ├── lexer.py
│   ├── ast_nodes.py
│   ├── errors.py
│   ├── parser.py
│   ├── typechecker.py
│   └── interpreter.py
└── tests/
    ├── task1_exponent.ml
    ├── task1_max.ml
    ├── task1_modulo.ml
    └── public/
        ├── 01_arithmetic.ml
        ├── 02_let_if.ml
        ├── 03_scoping.ml
        ├── 04_type_error.ml
        ├── 05_parse_error.ml
        ├── negative_modulo.ml
        ├── power_check.ml
        ├── runtime_division_by_zero.ml
        ├── scoping_test_1.ml
        ├── scoping_test_2.ml
        ├── second_parse_error.ml
        ├── second_type_error.ml
        └── variant_check.ml
```

## Running MiniLang

Run all commands from the project root directory.

### Display the AST

```bash
python minilang.py ast FILE
```

### Perform type checking

```bash
python minilang.py check FILE
```

### Execute with static scoping

```bash
python minilang.py run FILE --scope=static
```

### Execute with dynamic scoping

```bash
python minilang.py run FILE --scope=dynamic
```

Replace `FILE` with the path to a MiniLang `.ml` program.

## Running the automated tests

Run every test program under the `tests/` directory:

```bash
python run_tests.py
```

Run all tests in the `tests` directory explicitly:

```bash
python run_tests.py tests
```

Run only the public test programs:

```bash
python run_tests.py tests/public
```

The test runner checks the expected AST, type-checking and execution results specified in the comments at the top of each test program. It prints PASS or FAIL for each expectation and writes the commands and actual outputs to `results.txt`.

The three variant test files do not contain `# expect` directives, so the test runner may report them as skipped. They can be run individually using the commands below.

## Individual test commands

### Variant tests

**Exponentiation**

```bash
python minilang.py ast tests/task1_exponent.ml
python minilang.py check tests/task1_exponent.ml
python minilang.py run tests/task1_exponent.ml --scope=static
python minilang.py run tests/task1_exponent.ml --scope=dynamic
```

**Maximum function**

```bash
python minilang.py ast tests/task1_max.ml
python minilang.py check tests/task1_max.ml
python minilang.py run tests/task1_max.ml --scope=static
python minilang.py run tests/task1_max.ml --scope=dynamic
```

**Modulo**

```bash
python minilang.py ast tests/task1_modulo.ml
python minilang.py check tests/task1_modulo.ml
python minilang.py run tests/task1_modulo.ml --scope=static
python minilang.py run tests/task1_modulo.ml --scope=dynamic
```

### Public and additional tests

The following commands run each public/additional test program through the CLI. Run the automated test runner above to check the expected outputs recorded in the test files.

**01_arithmetic.ml**

```bash
python minilang.py ast tests/public/01_arithmetic.ml
python minilang.py check tests/public/01_arithmetic.ml
python minilang.py run tests/public/01_arithmetic.ml --scope=static
python minilang.py run tests/public/01_arithmetic.ml --scope=dynamic
```

**02_let_if.ml**

```bash
python minilang.py ast tests/public/02_let_if.ml
python minilang.py check tests/public/02_let_if.ml
python minilang.py run tests/public/02_let_if.ml --scope=static
python minilang.py run tests/public/02_let_if.ml --scope=dynamic
```

**03_scoping.ml**

```bash
python minilang.py ast tests/public/03_scoping.ml
python minilang.py check tests/public/03_scoping.ml
python minilang.py run tests/public/03_scoping.ml --scope=static
python minilang.py run tests/public/03_scoping.ml --scope=dynamic
```

**04_type_error.ml**

```bash
python minilang.py ast tests/public/04_type_error.ml
python minilang.py check tests/public/04_type_error.ml
python minilang.py run tests/public/04_type_error.ml --scope=static
python minilang.py run tests/public/04_type_error.ml --scope=dynamic
```

**05_parse_error.ml**

```bash
python minilang.py ast tests/public/05_parse_error.ml
python minilang.py check tests/public/05_parse_error.ml
python minilang.py run tests/public/05_parse_error.ml --scope=static
python minilang.py run tests/public/05_parse_error.ml --scope=dynamic
```

**negative_modulo.ml**

```bash
python minilang.py ast tests/public/negative_modulo.ml
python minilang.py check tests/public/negative_modulo.ml
python minilang.py run tests/public/negative_modulo.ml --scope=static
python minilang.py run tests/public/negative_modulo.ml --scope=dynamic
```

**power_check.ml**

```bash
python minilang.py ast tests/public/power_check.ml
python minilang.py check tests/public/power_check.ml
python minilang.py run tests/public/power_check.ml --scope=static
python minilang.py run tests/public/power_check.ml --scope=dynamic
```

**runtime_division_by_zero.ml**

```bash
python minilang.py ast tests/public/runtime_division_by_zero.ml
python minilang.py check tests/public/runtime_division_by_zero.ml
python minilang.py run tests/public/runtime_division_by_zero.ml --scope=static
python minilang.py run tests/public/runtime_division_by_zero.ml --scope=dynamic
```

**scoping_test_1.ml**

```bash
python minilang.py ast tests/public/scoping_test_1.ml
python minilang.py check tests/public/scoping_test_1.ml
python minilang.py run tests/public/scoping_test_1.ml --scope=static
python minilang.py run tests/public/scoping_test_1.ml --scope=dynamic
```

**scoping_test_2.ml**

```bash
python minilang.py ast tests/public/scoping_test_2.ml
python minilang.py check tests/public/scoping_test_2.ml
python minilang.py run tests/public/scoping_test_2.ml --scope=static
python minilang.py run tests/public/scoping_test_2.ml --scope=dynamic
```

**second_parse_error.ml**

```bash
python minilang.py ast tests/public/second_parse_error.ml
python minilang.py check tests/public/second_parse_error.ml
python minilang.py run tests/public/second_parse_error.ml --scope=static
python minilang.py run tests/public/second_parse_error.ml --scope=dynamic
```

**second_type_error.ml**

```bash
python minilang.py ast tests/public/second_type_error.ml
python minilang.py check tests/public/second_type_error.ml
python minilang.py run tests/public/second_type_error.ml --scope=static
python minilang.py run tests/public/second_type_error.ml --scope=dynamic
```

**variant_check.ml**

```bash
python minilang.py ast tests/public/variant_check.ml
python minilang.py check tests/public/variant_check.ml
python minilang.py run tests/public/variant_check.ml --scope=static
python minilang.py run tests/public/variant_check.ml --scope=dynamic
```



## Presentation

YouTube presentation: https://youtu.be/HAdZ7BiNLSQ
