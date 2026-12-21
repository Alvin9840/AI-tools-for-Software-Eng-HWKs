# AI Tools for Software Engineering — Coursework

Course exercises and projects for **AI Tools for Software Engineering**. Each numbered project is kept in its own folder with its own setup instructions and dependencies.

## Projects

| Folder | Contents |
| --- | --- |
| `project1/` | Module 1 Python exercises and Jupyter notebooks. |
| `project2/` | Machine learning with AI tools. |
| `project3/` | Mastermind prompting exercise. |
| `project4/` | Requirements engineering application. |
| `project5/` | Coding assistant application. |
| `project6/` | Retrieval augmented generation (RAG) features for Ducky. |
| `project7/` | Project 7 written work. |
| `project8/` | API and prompt testing with pytest. |
| `project9/` | Ducky application and supporting personas. |
| `activities/week-03/` | Prompting principles activity notebook. |

The histories from the six projects that previously had separate Git repositories have been integrated into this repository. Their files now sit directly under the matching numbered project folder.

## Getting started

Projects have separate dependencies. For example, to run the Module 1 notebooks with [uv](https://docs.astral.sh/uv/):

```powershell
cd project1
uv sync
uv run jupyter lab
```

Open `learn_python.ipynb` or `project1.ipynb` in Jupyter. Check the README in an individual project folder for its setup instructions.

## Secrets and local files

- Keep API keys in local `.env` files or `my_key.txt`; these files are ignored by Git.
- Virtual environments, tool caches, and generated files are ignored by Git.
- Course data and reference files may be kept locally where a project needs them; generated datasets and tool caches are ignored by Git.

## License

No license is provided for this coursework repository. All rights remain with their respective authors and course material owners.
