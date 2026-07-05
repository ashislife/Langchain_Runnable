# LangChain Runnables

This repository demonstrates the core Runnable components in LangChain for building flexible and composable LLM pipelines.

## Project Structure

```text
LangChain_Runnable/
├── runnable_branch.py
├── runnable_lambda.py
├── runnable_parallel.py
├── runnable_passthrough.py
├── runnable_sequence.py
├── use_runnable.py
├── README.md
├── LICENSE
└── .gitignore
```

## Features

- Runnable Sequence
- Runnable Parallel
- Runnable Branch
- Runnable Lambda
- Runnable Passthrough
- Runnable Composition

## Prerequisites

- Python 3.10+
- LangChain
- langchain-core
- python-dotenv

## Installation

Clone the repository:

```bash
git clone https://github.com/ashislife/Langchain_Runnable.git
```

Navigate to the project directory:

```bash
cd Langchain_Runnable
```

Install the required dependencies:

```bash
pip install langchain langchain-core python-dotenv
```

## Usage

Run any example individually:

```bash
python use_runnable.py
```

```bash
python runnable_sequence.py
```

```bash
python runnable_parallel.py
```

```bash
python runnable_branch.py
```

```bash
python runnable_lambda.py
```

```bash
python runnable_passthrough.py
```

## Files

| File | Description |
|------|-------------|
| `use_runnable.py` | Basic introduction to LangChain Runnables. |
| `runnable_sequence.py` | Demonstrates sequential execution using `RunnableSequence`. |
| `runnable_parallel.py` | Demonstrates parallel execution using `RunnableParallel`. |
| `runnable_branch.py` | Demonstrates conditional execution using `RunnableBranch`. |
| `runnable_lambda.py` | Demonstrates custom logic using `RunnableLambda`. |
| `runnable_passthrough.py` | Demonstrates passing data unchanged using `RunnablePassthrough`. |

## License

This project is licensed under the MIT License.
