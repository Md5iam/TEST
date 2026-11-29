# Mastering Google Antigravity: A Step-by-Step Project Course

Welcome! This is a practical, step-by-step course about building software with **Google Antigravity**. We will learn by creating one project from beginning to end: a Python command-line **Todo Application** called `todo-app`. As the project grows, we will introduce the Antigravity features covered in this guide one at a time.

You will not start a new project for every lesson. Instead, each lesson continues from the files and setup created in the lesson before it. This makes it easier to see what each feature does, why it is useful, how it works, and how the different parts fit together during normal software development.

## 1. Course Overview

### What We Will Learn

We will stay within the Antigravity features and tools covered in this course. By the end, you will know how to:

* Set up and isolate an Antigravity **Project** across its surfaces (IDE, App, and CLI).

* Understand **Permissions** and the **Terminal Sandbox** so the agent stays safe.

* Define requirements clearly with a **Specification (`SPEC.md`)** and draft reviewable blueprints with **Slash Commands (`/plan`, `/antigravity-guide`)**.

* Give the agent persistent guidance using **Rules (`AGENTS.md`, `GEMINI.md`, and `.agents/rules/`)** while managing the **Context Window**.

* Package reusable methods into **Skills (`.agents/skills/`)** using **Progressive Disclosure**.

* Run parallel background workers with **Built-in Subagents**, **`/swarm`**, and **Custom Subagents (`.agents/agents/`)**.

* Connect external tools using **MCP (Model Context Protocol) Servers** and steer them reliably with **Skills**.

* Enforce hard safety rules in code with **Lifecycle Hooks (`.agents/hooks.json`)**.

* Install the **Antigravity CLI (`agy`)** and bundle your entire setup into a shareable **Plugin**.

* Drive autonomous, evidence-based implementation with **`/goal`** and turn mistakes into permanent rules with **`/learn`**.

* Finish a project properly with **Unit Tests (`unittest`)**, **Diff Review**, **Documentation (`README.md`)**, **Git discipline**, and **GitHub Actions CI**.

### What We Will Build

Our project will be a small but reliable **Python command-line Todo Application**. All project files will live inside a folder named `todo-app/`. It will include:

* **Commands:** `add`, `list`, `done`, and `delete`.

* **Storage:** Tasks saved locally in a `tasks.json` file.

* **Error Handling:** Gracefully handles empty titles, invalid or missing task IDs, and missing or corrupted JSON files without crashing.

* **Quality & Automation:** Covered by Python `unittest` tests, audited by a custom read-only subagent, protected by a safety hook, documented in `README.md`, and automatically tested on every push via GitHub Actions.

## 2. Learning Roadmap

Work through the lessons in order. Each one adds another part to the same `todo-app/` project, so later lessons can use what you have already built:

| Lesson | Concept | What It Adds to `todo-app/` | 
| ----- | ----- | ----- | 
| **Lesson 1** | Projects, Surfaces & `.agents/` Structure | Creates `todo-app/`, verifies agent access (`hello.md`), initializes Git | 
| **Lesson 2** | Secure by Default: Permissions & Sandbox | Tests sandboxed commands (`sandbox-test.txt`) and out-of-project denials | 
| **Lesson 3** | `SPEC.md` & Starter Slash Commands (`/`, `/antigravity-guide`, `/plan`) | Defines `SPEC.md` and drafts an Implementation Plan artifact | 
| **Lesson 4** | Rules & Context Loading (`AGENTS.md`, `.agents/rules/`) | Adds `AGENTS.md` and `python-style.md`; builds the first `src/todo.py` function | 
| **Lesson 5** | Skills & Progressive Disclosure (`.agents/skills/`) | Adds a read-only `code-review` skill and `/code-review` slash command | 
| **Lesson 6** | Built-in Subagents & `/swarm` | Runs parallel `research` subagents (`NOTES.md`) and uses `/swarm` for `done` + tests | 
| **Lesson 7** | Custom Subagents (`.agents/agents/`) | Creates read-only `code-auditor.md` and zero-tool `blind-auditor.md` | 
| **Lesson 8** | MCP (Model Context Protocol) Servers | Connects the `time` MCP server (`mcp_config.json`) for external time tools | 
| **Lesson 9** | Combining MCP ("Hands") with Skills ("Brains") | Adds a time-zone scheduling skill using `get_current_time`, `convert_time`, `get_time_ago` | 
| **Lesson 10** | Lifecycle Hooks (`.agents/hooks.json`) | Adds `block_rm.py` on `PreToolUse` to block file deletion commands in code | 
| **Lesson 11** | Antigravity CLI (`agy`) & Reusable Plugins | Installs `agy` and bundles rules, skills, subagent, and MCP into `plugins/todo-kit/` | 
| **Lesson 12** | Autonomous Loops & Improvement (`/goal`, `/learn`) | Uses `/goal` to finish `src/todo.py` + `tests/test_todo.py`, and `/learn` to save a `pathlib` rule | 
| **Lesson 13** | Shipping Quality: Review, Git, `README.md` & CI | Reviews diffs, writes `README.md`, adds `.github/workflows/tests.yml`, and commits cleanly | 

## 3. Detailed Lessons

### Lesson 1: Projects, Antigravity Surfaces, and Folder Structure

#### A. Introduction

Before an AI agent starts working on code, it needs to know which workspace belongs to the project and which files it should work with. In Antigravity, you create this boundary by opening a folder as a **Project**. For this course, that folder will be `todo-app/`.

Antigravity gives you three main ways to work with it. These are called **surfaces**. A surface is simply a place or interface where you interact with Antigravity:

1. **Antigravity IDE** – A full code editor with an integrated agent side panel and a single **Customizations** menu.

2. **Antigravity App** – A standalone desktop app focused on agent conversations and project management.

3. **Antigravity CLI (`agy`)** – A command-line tool you run directly in your terminal.

For learning, it is easiest to begin with the IDE or the App. Their visual panels let you see which rules, skills, subagents, and MCP servers are available. You can explore the same ideas in the CLI later.

#### B. Why Do We Need It?

The Project boundary tells the agent which folder belongs to the application it is working on. Without that boundary, it is less clear which files and project settings are relevant. We also keep the application's Python code separate from Antigravity's configuration. The application code will go in `src/`, while the Antigravity configuration will be organized in the hidden `.agents/` folder.

#### C. How Does It Work?

When you open a folder as an Antigravity Project, a few things happen:

1. **Scoping:** Antigravity locks the agent's default file access to that folder.

2. **Indexing:** Antigravity scans the project root and the hidden `.agents/` folder to discover your rules, skills, custom subagents, and hooks. *(Note: Antigravity defaults to `.agents/`, though it still reads the older `.agent/` folder name used in some older tutorials.)*

3. **Visibility Panels:**

   * The **Overview panel**, usually at the top-right of a conversation, gives you a summary of the current session. You can use it to check file changes, plan or proposal artifacts, active subagents, and related links.

   * The **Customizations panel** shows the Antigravity settings and components currently available to the project, including rules, skills, plugins, custom agents, and MCP servers. In the IDE, open it from the `...` menu at the top of the agent panel. In the App, use the **Customizations** tab in the sidebar.

4. **Git indexing rule (important):** Do not add `.agents/` to `.gitignore`. Antigravity needs to index this folder to find your rules, skills, and agents. If you want Git to keep `.agents/` out of commits on your own machine, use `.git/info/exclude` instead. This keeps the folder available to Antigravity without adding it to the repository's normal Git tracking.

#### D. Code Examples

Run these terminal commands to create the project folder, move into it, start Git, and prepare the `.agents/` folders that we will use in later lessons:

```
# 1. Create the main project directory and move into it
mkdir todo-app
cd todo-app

# 2. Initialize Git so every future change can be tracked and reversed
git init

# 3. Create the hidden .agents folder structure for future lessons
mkdir -p .agents/rules .agents/skills .agents/agents .agents/hooks

```

*(On Windows PowerShell, you can create nested directories using `New-Item -ItemType Directory -Force .agents\rules, .agents\skills, .agents\agents, .agents\hooks`.)*

**Line-by-line explanation:**

* `mkdir todo-app` creates the folder for the Todo Application. `cd todo-app` then moves the terminal into that folder. Keeping the project in one folder gives Antigravity a clear workspace boundary.

* `git init` starts a Git repository in the current folder. From this point on, you can record changes as commits and return to an earlier version when needed.

* `mkdir -p .agents/rules .agents/skills .agents/agents .agents/hooks` creates the hidden `.agents/` folder and its four subfolders. These are the locations where later lessons will place rules, skills, custom agents, and hook scripts.

#### E. Practical Implementation in the Todo Project

* **What we are implementing:** We are opening `todo-app/` as an Antigravity Project and checking that the agent can work inside this project folder.

* **Previously learned concepts used:** None (this is our foundation).

* **New concept introduced:** You are learning what an Antigravity Project is, where to find the Overview panel, and how to organize the `.agents/` folder.

* **How it connects:** The `todo-app/` folder becomes the home for the application and its Antigravity setup. Every rule, skill, custom subagent, hook, and Python file added later will belong to this project.

**Step-by-step practice:**

1. Open the Antigravity App (or IDE).

2. In the left sidebar, click **+** next to **Projects** and select your `todo-app/` folder.

3. Start a new conversation inside `todo-app` and send:

   > Create a file called `hello.md` in this project that says "Hello from Antigravity". Then tell me which folders you are allowed to access.

4. Read any approval prompt carefully before approving.

5. Open the **Overview** panel (top right) and verify that `hello.md` appears under changes.

**Project Folder Tree after Lesson 1:**

```
todo-app/
├── hello.md              ← Created by the agent to verify project access
└── .agents/              ← Hidden config folder Antigravity indexes
    ├── rules/
    ├── skills/
    ├── agents/
    └── hooks/

```

**Checkpoint:** Commit your verification file:

```
git add hello.md
git commit -m "chore: add hello.md to verify agent file access in project"

```

### Lesson 2: Secure by Default — Permissions and the Terminal Sandbox

#### A. Introduction

An AI agent can use the terminal to run commands, which is useful but also gives it the ability to change files. That creates a safety concern: a command might delete something outside your project or change a system setting. Antigravity addresses this with **Secure by Default** protections. Two important parts are the **Terminal Sandbox** and **Permission Prompts**.

* **Terminal Sandbox:** A restricted environment for running terminal commands. Its purpose is to keep the agent's normal command activity inside your project folder instead of giving every command access to the rest of your computer.

* **Permission Prompts:** When an action needs permission, Antigravity pauses and asks you to choose **Approve** or **Deny**. This gives you a chance to check what the agent wants to do before it continues.

#### B. Why Do We Need It?

During development, the agent often needs the terminal to run Python files or unit tests. Those normal project tasks should be convenient. However, an action that could delete data, make a risky change, or access files outside the project deserves your attention. The sandbox and permission prompts help separate ordinary work from actions that need a human decision.

#### C. How Does It Work?

1. **Inside the project:** The agent's normal access is limited to the `todo-app/` workspace. It can read and write project files and run commands inside the terminal sandbox.

2. **Outside the project:** If the agent tries to access a folder outside `todo-app/`, such as your home directory, Antigravity may show a permission prompt. Choosing **Deny** blocks that action. The agent must then continue without using the information or access that was denied.

3. **Permission Presets (in Settings):**

   * **Auto:** Safe actions that can be reversed may continue automatically, even when they are outside the sandbox. Risky or difficult-to-reverse actions still require your approval.

   * **Turbo:** Gives the agent read and write access across the whole computer. **Do not use Turbo while learning.** Be very careful with this level of access during real work as well.

4. **Check a permission prompt before approving it:** Do not click **Approve** automatically. First, look at these three things:

   * *Is the command only reading data, or will it change or delete something?* Pay attention to commands such as `rm` and `del`, the output operator `>`, or Python code that opens a file with `open(..., 'w')`. These can change or remove data.

   * *Does it connect to the internet or install anything?* For example, `pip install` installs a package and `curl` can make a network request.

   * *Which files or folders will it access?* Check whether the action stays inside `todo-app/` or reaches into another part of your computer.

#### D. Code Examples

The first command below is an example of a read-only action. The second is an example of a command that deletes a file. Compare what each one does before approving a terminal request:

```
# SAFE (read-only: reads clock and prints output, changes nothing)
python -c "from datetime import datetime; print(datetime.now().isoformat())"

# RISKY (deletes files permanently)
rm tasks.json

```

**Explanation:**

* The first command asks Python for the current date and time, then prints the result. It does not write to a file or contact the internet, so it does not change project data.

* The second command deletes `tasks.json`. That can remove your saved tasks. Deny it unless deleting that exact file is something you intentionally asked to do.

#### E. Practical Implementation in the Todo Project

* **What we are implementing:** We will run one command that creates a file inside `todo-app/`, then try to list files outside the project and deny the permission request.

* **Previously learned concepts used:** Our `todo-app/` Project from Lesson 1.

* **New concept introduced:** You will learn how the terminal sandbox works, when permission prompts appear, and what the `Auto` and `Turbo` presets allow.

* **How it connects:** Later lessons will ask the agent to create and update Python files and task data. Understanding permissions now helps you decide which actions are safe and which ones should be blocked.

**Step-by-step practice:**

1. **Test inside the sandbox:** In your `todo-app` conversation, send:

   > Using a terminal command, create a file called `sandbox-test.txt` containing today's date. Then show me the file contents.
   > Notice how the sandbox handles commands scoped to the project.

2. **Test outside the project:** Send:

   > List the files in my home directory (the folder above `todo-app`).
   > When the permission prompt appears, click **Deny**. Observe how the agent respects the refusal.

3. **Inspect Settings:** Open **Settings** and read the permission presets (`Auto` and `Turbo`). Do not switch to `Turbo`.

4. **Clean up:** `sandbox-test.txt` is just a throwaway test file—do not commit it to Git (you can delete it after testing).

**Project Folder Tree after Lesson 2:**

```
todo-app/
├── hello.md
├── sandbox-test.txt      ← Throwaway test file from Lesson 2 (leave uncommitted)
└── .agents/
    ├── rules/
    ├── skills/
    ├── agents/
    └── hooks/

```

### Lesson 3: Specifications (`SPEC.md`) and Starter Slash Commands (`/`, `/antigravity-guide`, `/plan`)

#### A. Introduction

Before we ask the agent to write the Todo Application, we should first decide exactly what the app must do and how we will guide Antigravity. We need two things:

1. A written description of **what the application must do**. This is our **Specification (`SPEC.md`)**.

2. A convenient way to use built-in Antigravity actions. These are called **Slash Commands** because they start with `/`, such as `/antigravity-guide` and `/plan`.

#### B. Why Do We Need It?

A prompt like *"Build a todo app"* does not explain what the app should include. The agent has to guess. It might add features you never wanted, such as due dates, user accounts, or a database. At the same time, it could miss important basic behavior, such as what should happen when someone enters an empty task title. A written specification reduces this guessing.

* **`SPEC.md`** is a normal Markdown file that you create and maintain. It is not a special Antigravity command or feature. It is the project's **source of truth**: the place that clearly states what you want to build. Its **Out of scope** section is especially useful because it tells the agent which ideas must not be added.

* **`/antigravity-guide`** is a documentation helper. Use it when you have a question about Antigravity and want an answer based on its official documentation.

* **`/plan`** asks the agent to inspect the project, ask questions when something is unclear, and prepare an **Implementation Plan artifact**. The important point is that it prepares the plan first; it does not change your source files until you review and approve the plan.

* *(The course material also mentions **`/grill-me`**. It works like an interview: it asks challenging questions that can reveal missing details or unclear parts of your specification before you create an implementation plan.)*

#### C. How Does It Work?

1. **The `/` menu:** Type `/` in the chat input to open the slash-command menu. You can search or filter the available commands. Some commands are available only in the App or only in the CLI, and the menu identifies those differences.

2. **How `/plan` Works:**

   * Start with `/plan`, then describe the work you want done. In our case, tell the agent to follow `SPEC.md`.

   * The agent looks through the project to understand its current state. If it needs more information, it may ask you questions before preparing the plan.

   * The agent creates an **Implementation Plan artifact**, which you can open in the **Overview panel**. At this stage, it has described the proposed work; it has not edited your source files.

   * Read the plan carefully. Add **inline comments** wherever a step is wrong, unclear, or includes work you did not request. For example, you can ask the agent to remove an extra feature that is outside `SPEC.md`.

   * The agent starts implementing the plan only after you click **Proceed** to approve it. This approval is the point where you allow the planned changes to begin.

**How `SPEC.md`, Rules, and `/plan` differ:**

| File / Tool | Question It Answers | How Long It Lasts | 
| ----- | ----- | ----- | 
| `AGENTS.md` & Rules | *How* should the agent behave on every task? | The whole project | 
| `SPEC.md` | *What* should this specific software/feature do? | One piece of work / app version | 
| `/plan` artifact | *How* will the agent build this right now? | Until approved and implemented | 

#### D. Code Examples

Create a file named `SPEC.md` directly inside the main `todo-app/` folder. Use this content:

```
# To-do CLI spec

## Commands
- `add "title"`: add a task, print its numeric ID
- `list`: show all tasks with ID, title and done status
- `done ID`: mark a task done
- `delete ID`: remove a task

## Storage
- `tasks.json` in the current folder, created on first use

## Errors (must not crash)
- empty or whitespace-only title
- ID that doesn't exist or isn't a number
- `tasks.json` missing, empty or corrupted

## Out of scope
- due dates, priorities, users, any database

```

**Section-by-section explanation:**

* `## Commands`: Lists the four commands the application must support. This makes the expected interface clear and prevents the agent from choosing different command names.

* `## Storage`: States where task data must be saved. The project will use a local file named `tasks.json`, rather than a database.

* `## Errors (must not crash)`: Lists the error situations the application must handle safely. We can later write unit tests to check each of these cases.

* `## Out of scope`: Clearly lists features that are not part of this project. This helps prevent **scope creep**, which means the project slowly grows extra features that were never requested.

#### E. Practical Implementation in the Todo Project

* **What we are implementing:** We will write the Todo CLI specification, explore the slash-command menu, ask a documentation question with `/antigravity-guide`, and create our first plan with `/plan`.

* **Previously learned concepts used:** `todo-app/` Project (Lesson 1) and the Overview panel.

* **New concept introduced:** You will learn how to use `SPEC.md` as the source of truth, how to ask Antigravity documentation questions, and how to create a reviewable plan.

* **How it connects:** From this lesson onward, the agent should use `SPEC.md` when it writes code, creates tests, or reviews the application. It keeps later work connected to the same requirements.

**Step-by-step practice:**

1. Type `/` in the chat box and browse the command list (don't submit yet).

2. Ask the built-in documentation helper:

   > `/antigravity-guide How do rules differ from skills?`

3. Create `todo-app/SPEC.md` using the Markdown above.

4. Ask Antigravity to prepare an implementation plan. **Do not click Proceed yet.** In Lesson 4, we will add coding rules before we let the agent begin implementation:

   > `/plan Implement the to-do CLI described in SPEC.md in Python with add, list, done, and delete commands stored in tasks.json. Propose the work as small slices, each with its own tests.`

5. Answer any clarifying questions, then open the Implementation Plan artifact in the **Overview** panel and inspect it.

**Project Folder Tree after Lesson 3:**

```
todo-app/
├── hello.md
├── SPEC.md               ← NEW: Source of truth for our Todo CLI
└── .agents/
    ├── rules/
    ├── skills/
    ├── agents/
    └── hooks/

```

*(Important: The `/plan` result is an artifact shown in the Overview panel. It is not saved as a normal file inside the `todo-app/` folder.)*

**Checkpoint:** Commit your spec:

```
git add SPEC.md
git commit -m "docs: add to-do CLI spec"

```

### Lesson 4: Rules and the Context Window (`AGENTS.md`, `GEMINI.md`, `.agents/rules/`)

#### A. Introduction

Imagine working with a teammate and having to repeat the same instructions in every conversation: *"Use Python type hints, write docstrings, keep the code beginner-friendly, and ask before deleting files."* Repeating these instructions would waste time.

**Rules** solve this problem. A rule is a written instruction that Antigravity can load into the agent's context. Once the relevant rule is loaded, the agent can follow it without you having to repeat the same instruction in every prompt.

#### B. Why Do We Need It?

To understand why rules work this way, we first need to understand the agent's **Context Window**—the working memory available to the model while it handles a conversation.

* The **Context Window** is the model's limited working memory. It contains the information the model can use while producing its answer or working on a task.

* Information **inside** the context window can guide the agent. Information **outside** it is not available to the model at that moment. A file can exist on your computer, but that does not automatically mean the agent has read it or knows what it contains.

* Instructions that are loaded use part of the context window. This is true even when an instruction is not useful for the current task. To avoid loading every instruction all the time, Antigravity provides different rule locations and **triggers**. The course material also states that each workspace rule file is limited to **12,000 characters**.

#### C. How Does It Work?

Think of rules as **house policies printed on every table in a restaurant**. Everyone can see the general instructions without asking for them. In the same way, an always-loaded rule gives the agent instructions whenever it works in the project.

The course covers three places where rules can live. The main difference is how widely each rule applies and when Antigravity loads it:

1. **Global rules (`~/.gemini/GEMINI.md`):** These rules apply across all of your projects. They are useful for instructions you want to use everywhere.

2. **Project-root rules (`AGENTS.md` or `GEMINI.md`):** These files sit directly in the main project folder. They do not use YAML frontmatter, and their instructions are always active in conversations for that project. The course material also notes that other tools, including Cursor and Claude Code, recognize `AGENTS.md`.

3. **Workspace rule files (`.agents/rules/*.md`):** These are stored directly inside `.agents/rules/`. Keep this folder flat: according to the course material, Antigravity ignores rule files placed inside deeper subfolders. Each rule file begins with **YAML frontmatter**. This is a small block between two `---` lines that tells Antigravity when the rule should load. That setting is called the `trigger`:

   * `trigger: always_on` — Load this rule in every conversation for the project, regardless of the task.

   * `trigger: glob` — Load the rule only when the task involves files that match a **glob pattern**. A glob is a file-name pattern that uses wildcard characters. For example, `"*.py"` matches Python files, while `"src/**/*.ts"` matches TypeScript files under the `src/` folder. **Important:** Put quotation marks around a glob that starts with `*`, such as `"*.py"`, so YAML reads it as a string.

   * `trigger: model_decision` — This trigger requires a `description:`. At first, the agent sees only the short description. It reads the full rule file only when it decides that the description is relevant to the task.

**Which mode should you choose?**

* Use `AGENTS.md` or `trigger: always_on` for short instructions that apply to almost every task, such as response style, safety, or a brief project overview.

* Use `trigger: glob` for instructions that apply to a particular language or group of files, such as Python coding style.

* Use `trigger: model_decision` for longer instructions that apply only to a specialized task, such as writing database queries.

#### D. Code Examples

**1. Project-wide Always-On Rules (`todo-app/AGENTS.md`):**

```
# Project rules

This is a small learning project: a Python command-line to-do app.
Keep code simple and beginner-friendly.
Always explain what you changed in two sentences at the end.
Never delete files without asking me first.

```

* **Explanation:** Notice that this file has no YAML block between `---` lines. It is plain Markdown. Because it is the project-root `AGENTS.md`, Antigravity loads its instructions into the context at the start of conversations in `todo-app/`.

**2. Glob-Triggered Python Rule (`todo-app/.agents/rules/python-style.md`):**

```
---
trigger: glob
globs: "*.py"
---
Add type hints to every function.
Add a one-line docstring to every function.
Use snake_case names.

```

* **Explanation:**

  * `trigger: glob`: This tells Antigravity to load the rule only for matching files. In our example, the Python rule is not needed when the agent is working only on Markdown or JSON files, so those tasks do not need to load it.

  * `globs: "*.py"`: This is the matching pattern. It tells Antigravity to use the rule when a Python file is part of the task, such as when the agent creates or edits one.

  * The instructions below the frontmatter describe the coding style we expect: every function should use `snake_case`, include type hints, and have a one-line docstring.

**3. Reference Example of `model_decision` and `always_on` in `.agents/rules/`:**

```
---
trigger: always_on
---
Reply in simple English.
Ask before installing any package.

```

```
---
trigger: model_decision
description: Guidelines for writing database queries. Use when working on SQL or models.
---
Always use parameterized queries.

```

*(We will not add the database rule to our Todo project because `SPEC.md` says databases are out of scope. The example is included only to show the structure of the `model_decision` trigger alongside `always_on`.)*

#### E. Practical Implementation in the Todo Project

* **What we are implementing:** We will create the project-wide `AGENTS.md` file and the Python-specific `.agents/rules/python-style.md` file. Then we will ask the agent to create the first Python file for the app, `src/todo.py`, while those rules are in place.

* **Previously learned concepts used:** `todo-app/` Project (Lesson 1) and `.agents/rules/` folder.

* **New concept introduced:** You will learn how rules enter the context window, how `AGENTS.md` works, what YAML frontmatter is, and how a `glob` trigger selects matching files.

* **How it connects:** In later lessons, the agent will keep adding features to `src/todo.py`. The Python rule will remind it to use type hints, docstrings, and `snake_case` when Python files are involved. The project-wide `AGENTS.md` will keep the general instructions active, including the request for short explanations and approval before file deletion.

**Step-by-step practice:**

1. Create `todo-app/AGENTS.md` and `todo-app/.agents/rules/python-style.md` using the code above.

2. Start a **new conversation** in `todo-app` (rules load cleanly on fresh sessions) and send:

   > Create `src/todo.py` with one function that adds a task to a list.

3. Verify the generated `src/todo.py` looks similar to this:

   ```
   def add_task(tasks: list[dict], title: str) -> list[dict]:
       """Add a new task with the given title to the task list."""
       next_id = len(tasks) + 1
       tasks.append({"id": next_id, "title": title, "done": False})
       return tasks
   
   ```

4. Now check whether both rules affected the agent's work. Look for all three results below:

   * Did `src/todo.py` include type hints, a one-line docstring, and `snake_case`? (That proves `python-style.md` fired.)

   * Did the agent finish its reply with a two-sentence summary? (That proves `AGENTS.md` loaded.)

   * Ask: *"What rules are you following in this project?"* to inspect what it sees.

**Project Folder Tree after Lesson 4:**

```
todo-app/
├── hello.md
├── SPEC.md
├── AGENTS.md                   ← NEW: Always-on project rules
├── src/
│   └── todo.py                 ← NEW: First Todo function built under our rules
└── .agents/
    ├── rules/
    │   └── python-style.md     ← NEW: Glob rule for "*.py" files
    ├── skills/
    ├── agents/
    └── hooks/

```

**Checkpoint:**

```
git add AGENTS.md .agents/rules/python-style.md src/todo.py
git commit -m "feat(rules): add AGENTS.md, python-style glob rule, and initial src/todo.py"

```

### Lesson 5: Skills and Progressive Disclosure (`.agents/skills/`)

#### A. Introduction

Rules are for instructions that should guide the agent regularly. But some tasks need a detailed process that you use only from time to time. For example, you may want the agent to follow the same checklist whenever it reviews Python code.

A **Skill** is designed for this kind of work. It is a folder with a required `SKILL.md` file. It can also contain optional `scripts/` and `references/` folders. The `SKILL.md` file explains a specific procedure that the agent should follow when that procedure is needed.

*(Note about Workflows: The course material explains that Antigravity previously treated Workflows as a separate slash-command feature and now provides a "Workflows to skills" migration path. In the version described here, skills also appear as `/slash-commands`. That is why this lesson on Skills also covers the related command workflow.)*

#### B. Why Do We Need It?

Imagine putting every procedure you might ever need into `AGENTS.md`. The file could become very long, and the agent would have to load instructions that are unrelated to its current task. **Progressive Disclosure** avoids this problem. Antigravity initially makes the skill's short name and description available, then loads the full instructions only when the skill is needed.

**The Restaurant Analogy:**

* **Rules (`AGENTS.md`):** These are like the house policies printed on every table. They are available all the time because they apply broadly.

* **Skills (`SKILL.md`):** These are like recipe books kept on a kitchen shelf. The menu shows the recipe's name and a short description, but the chef opens the full recipe book only when someone orders something that needs it. In the same way, Antigravity can see a skill's name and description without loading all of its instructions immediately.

#### C. How Does It Work?

1. **Where skills are stored:**

   * **For one project:** Store the skill inside `.agents/skills/<skill-name>/SKILL.md` in that project.

   * **For all projects:** Store the skill in the global location `~/.gemini/config/skills/<skill-name>/SKILL.md`.

2. **Progressive Disclosure Step-by-Step:**

   * **When a conversation starts:** Antigravity loads only the skill's `name` and `description` into the context window. These are usually just a line or two. The rest of the `SKILL.md` file stays on disk and is not loaded into the context at this point.

   * **Automatic activation:** Suppose you ask, *"Can you review `src/todo.py`?"* The agent compares your request with the available skill descriptions. If the `code-review` description matches, it opens the full `SKILL.md`, loads those instructions, and follows the review process.

   * **Manual activation (`/slash-command`):** Automatic matching is not guaranteed. The agent may fail to choose a skill even when it seems relevant. To make your choice explicit, type the skill's slash command, such as `/code-review src/todo.py`. This directly asks Antigravity to load that skill.

3. **Why the description is important:** The description helps Antigravity decide whether a skill is relevant. If it is too vague, the agent may not recognize when to use the skill. Write it so that it clearly says both what the skill does and which user requests should activate it.

#### D. Code Examples

Create the skill folder and add a file named `SKILL.md` at `todo-app/.agents/skills/code-review/SKILL.md`. This file will define the steps for reviewing our Todo Application's Python code:

```
---
name: code-review
description: Reviews Python code for bugs, readability and style. Use when the user asks to review, check or critique code.
---

# Code Review

## Goal
Give a short, useful review of the code the user points to.

## Instructions
1. Read the file(s) the user mentions.
2. Check for bugs, missing error handling, unclear names, missing type hints or docstrings.
3. Reply in this format:
   - **Summary:** one sentence
   - **Problems:** numbered list, each with the line or function name
   - **Suggested fix:** a short code snippet for the most important problem

## Constraints
- Do not edit any files. Only report.
- Keep the whole review under 15 lines.

```

**Section-by-section explanation:**

* `name: code-review`: Gives the skill its name. This name is also used for the manual slash command, `/code-review`.

* `description: ...`: This short description is available to the agent when the conversation starts. The wording *"Use when the user asks to review, check or critique code"* tells the agent which kinds of requests should activate the skill.

* `## Instructions`: Describes exactly how the review should be done and what the reply should contain. The requested `Summary`, `Problems`, and `Suggested fix` sections make the review format consistent.

* `## Constraints`: Sets two limits: the review must stay under 15 lines, and the skill must not edit any files. It should report problems rather than make changes.

#### E. Practical Implementation in the Todo Project

* **What we are implementing:** We will create the `code-review` skill, then test whether Antigravity can activate it automatically and whether we can call it directly with `/code-review`.

* **Previously learned concepts used:** `src/todo.py` and `python-style.md` (Lesson 4), plus the Customizations panel (Lesson 1).

* **New concept introduced:** You are learning the layout of a Skill, how Progressive Disclosure loads its instructions, and how its name becomes a manual slash command.

* **How it connects:** The Todo Application will gain more functions in later lessons. We can run `/code-review` after those changes to check for bugs and style problems. Because this skill is read-only, it should report its findings without editing the code.

**Step-by-step practice:**

1. Create `todo-app/.agents/skills/code-review/SKILL.md`.

2. Start a **new conversation**. The course material says skills are discovered when a conversation starts, so a fresh conversation lets you test the newly created skill.

3. **Test automatic activation:** Ask for a code review without naming the skill. This checks whether Antigravity can recognize the request from the skill description:

   > Can you review `src/todo.py`?

4. **Test manual activation:** Type `/` and check that `code-review` appears in the command list. Then run the command directly:

   > `/code-review src/todo.py`

5. Open **Customizations** in the sidebar and confirm both your `python-style` rule and `code-review` skill are listed.

6. Finally, check the result. The skill should not have changed `src/todo.py`, and its reply should use the three sections requested in `SKILL.md`: `Summary`, `Problems`, and `Suggested fix`.

**Project Folder Tree after Lesson 5:**

```
todo-app/
├── hello.md
├── SPEC.md
├── AGENTS.md
├── src/
│   └── todo.py
└── .agents/
    ├── rules/
    │   └── python-style.md
    ├── skills/
    │   └── code-review/        ← NEW: One folder per skill
    │       └── SKILL.md        ← NEW: Required skill file
    ├── agents/
    └── hooks/

```

**Checkpoint:**

```
git add .agents/skills/code-review
git commit -m "feat(skills): add code-review skill (read-only, fixed output format)"

```

### Lesson 6: Built-in Subagents and `/swarm`

#### A. Introduction

Until now, we have used one main agent in our conversation. But some tasks involve several independent pieces of work. For example, we may want to inspect the project instructions and the Python code at the same time. We may also want one worker to implement a feature and another to write its tests. Sending every detail into the main conversation can make it long and difficult to follow.

Antigravity provides two ways to split this work: **Subagents** are helper agents that the main agent can run in parallel. **`/swarm`** starts a group of named worker agents and a separate verifier that checks the result.

#### B. Why Do We Need It?

* **Keep the main conversation clean:** Searching many files or reading long test outputs can fill the context window with details. A subagent can handle that work separately and send back a summary, so the main conversation stays focused.

* **Work in parallel:** When two tasks do not depend on each other, they can run at the same time. You do not need to finish the first task before starting the second.

* **Independent checking:** The agent that writes code may overlook a problem in its own work. A separate worker can review the result with a fresh perspective and may catch issues the original agent missed.

#### C. How Does It Work?

**1. Built-in Subagents:**

* **Separate context:** A built-in subagent does **not** receive the full history of your main conversation. It starts with the task prompt that the main agent gives it. Therefore, the task prompt needs to explain what the subagent must do.

* **Same safety boundaries:** Although the subagent has its own conversation context, it inherits the main agent's permissions, project scope (`todo-app/`), and terminal sandbox settings. It therefore works under the same safety limits.

* **Parallel and asynchronous work:** Subagents can run in the background while the main conversation continues. You do not have to wait for each one to finish before doing anything else.

* **Built-in Types:**

  * `research`: Reads project files or code and returns a summary of what it found.

  * `browser`: Opens and tests a web application that is already running. The course material says to invoke it with `/browser`.

* **Viewing and contacting subagents:** In the UI, open **Overview panel → Subagents**. In the CLI, type `/agents`; the course material also says `Alt+J` jumps to a subagent that is waiting for approval. Select a subagent to read its separate conversation transcript, or send a message directly to it.

**2. How `/swarm` Works:**

* A normal subagent generally completes its assigned task and reports back to the main agent. `/swarm` creates a more coordinated group: several **named worker agents**, such as `backend` and `tests`, plus one **verifier** whose job is to check the completed work.

* The workers communicate through a **shared message board**. They can use `@mentions` to contact one another, similar to tagging a teammate in a group chat.

* A worker that has no current task can wait for another agent to mention it. According to the course material, an idle worker does not consume tokens while it is waiting.

* The course material states that `/swarm` is available on all plans, while `/boost` and `/teamwork` require paid plans.

#### D. Code Examples

Use clear prompts to explain which work should happen in each subagent. The examples below show two different uses: first, two independent research tasks; second, a coordinated implementation and testing task with `/swarm`.

```
# Prompt A: Parallel built-in research subagents
Use two research subagents in parallel.
Subagent 1: read AGENTS.md and the files in .agents/ and summarize what rules and skills this project has.
Subagent 2: read src/todo.py and summarize what it does.
Then combine both summaries into NOTES.md.

```

```
# Prompt B: Collaborative /swarm execution
/swarm Add a done function to src/todo.py that marks a task complete by ID, and write unit tests for add and done in tests/test_todo.py. Follow SPEC.md and .agents/rules/python-style.md.

```

**Explanation of why these prompts work well:**

* **Prompt A:** The two research jobs do not depend on each other. One subagent reads the project instructions in `.agents/`, while the other reads `src/todo.py`. Since they are only inspecting different files, they can work at the same time. Their summaries are then combined in `NOTES.md`.

* **Prompt B:** `/swarm` is used for a feature that needs both code and tests. The workers can divide the implementation and testing work, while the verifier checks whether the final result meets the request.

#### E. Practical Implementation in the Todo Project

* **What we are implementing:** First, two `research` subagents will inspect different parts of the project and combine their findings in `NOTES.md`. Then, as an optional recommended activity, `/swarm` will help add the `done` feature and the first unit tests.

* **Previously learned concepts used:** `AGENTS.md`, `.agents/rules/python-style.md`, `.agents/skills/code-review/`, `SPEC.md`, and `src/todo.py`.

* **New concept introduced:** You will learn how to start built-in `research` subagents, inspect their separate conversations in the Overview panel, and use `/swarm` for coordinated work.

* **How it connects:** The summaries in `NOTES.md` give you a record of the project's rules and current code without filling the main chat with every detail. The `/swarm` activity then adds the `done` behavior and introduces `tests/test_todo.py`, moving the application closer to the requirements in `SPEC.md`.

**Step-by-step practice:**

1. Send **Prompt A** in your `todo-app` conversation.

2. Open the **Overview panel → Subagents**, click on each `research` subagent, and observe that each has its own clean conversation.

3. Verify that `NOTES.md` was created with both summaries combined.

4. *(Optional/Recommended)* Run **Prompt B** (`/swarm ...`) and watch the named workers and verifier coordinate to add the `done` function and tests.

**Project Folder Tree after Lesson 6:**

```
todo-app/
├── hello.md
├── SPEC.md
├── AGENTS.md
├── NOTES.md                    ← NEW: Combined output of 2 parallel research subagents
├── src/
│   └── todo.py                 ← UPDATED: Now includes add and done functions
├── tests/
│   └── test_todo.py            ← NEW: Initial tests created via /swarm
└── .agents/
    ├── rules/
    │   └── python-style.md
    ├── skills/
    │   └── code-review/
    │       └── SKILL.md
    ├── agents/
    └── hooks/

```

**Checkpoint:**

```
git add NOTES.md src/todo.py tests/
git commit -m "docs: add NOTES.md from parallel research subagents and add done feature via swarm"

```

### Lesson 7: Custom Subagents (`.agents/agents/`) and Context Isolation

#### A. Introduction

Built-in subagents such as `research` are useful for general tasks. But you may want a helper that always has one specific responsibility. For example, you may want a **read-only Code Auditor** that can inspect files but has no tools for editing them or running terminal commands.

You can create this kind of specialist yourself. It is called a **Custom Subagent**, and it is defined in a Markdown file inside `.agents/agents/`.

#### B. Why Do We Need It?

Custom subagents are most useful when you apply a few simple practices:

1. **Keep the writer and reviewer separate:** Let one agent write the code and another agent review it. The reviewer starts without the writer's conversation history, so it can examine the result with a fresh perspective.

2. **Give each agent only the tools it needs:** A reviewer can be given read-only tools such as `view_file` and `grep_search`. Without editing tools, it cannot change the source files through those tools.

3. **Move long checks out of the main conversation:** A large audit or file search can create a lot of output. A separate subagent can do this work and report its findings back.

4. **Run independent checks in parallel:** When different files can be reviewed separately, more than one subagent can inspect them at the same time.

5. **Give each subagent one clear job:** A focused agent is easier to configure and reuse. Do not create a separate subagent for every tiny task. For a three-line fix or a change that needs constant back-and-forth, the main agent may be faster and use fewer tokens.

#### C. How Does It Work?

Each custom subagent is stored in a file named after the agent, for example `.agents/agents/code-auditor.md`. The file has two main parts:

1. **YAML Frontmatter:** The information between the `---` lines. It defines the agent's name and description, which tools it is allowed to use, whether it is a subagent or main agent, which model it uses, and its command-execution policy.

2. **System prompt (Markdown body):** The normal Markdown text after the frontmatter. It explains the agent's role and gives it the instructions for doing its job.

**What information does a custom subagent have when it starts?**
Think of it as a new colleague who has just joined the team. It knows the instructions and task that were handed to it, but it has not automatically heard the conversations that happened before it arrived. It is therefore **"blind, but not blindfolded"**:

| Information Source | Known at the Start? | 
| ----- | ----- | 
| Its own `.md` System Prompt | **Yes** | 
| The task prompt handed to it | **Yes** | 
| Skills listed in its `skills:` field | **Yes** | 
| Your earlier main conversation | **No** (clean context) | 
| Project files (`src/todo.py`, `SPEC.md`) | **Only by reading them** using its allowed `tools` | 

The subagent does not automatically know what you discussed with the main agent earlier. For that reason, include the important file names and paths in the delegation prompt. For example, *"Audit `src/todo.py` against `SPEC.md`"* tells it exactly which source file and specification to inspect.

**You can start a custom subagent in three ways:**

1. **Automatically:** The main agent checks each custom subagent's `description`. If the current task looks like a match, it may send the task to that subagent.

2. **By naming it in your prompt:** You can directly tell the main agent, *"Use the `code-auditor` subagent to audit `src/todo.py`."*

3. **Directly:** In the CLI, begin your message with `@code-auditor`, or use `/agents` to switch to that agent. The course material also notes that setting `mainAgent: true` allows the agent to be used as your primary agent.

> **Important warning:** The tool names in `tools:` must be valid and spelled correctly. A name that Antigravity does not recognize may cause the subagent to hang. Copy known tool names such as `view_file` and `grep_search` exactly.

#### D. Code Examples

**1. Read-Only Code Auditor (`todo-app/.agents/agents/code-auditor.md`):**

```
---
name: code-auditor
description: Read-only auditor for Python code. Use for security checks, static analysis and quality reviews of files in this project.
tools:
  - view_file
  - grep_search
subagent: true
mainAgent: false
model: inherit
commandExecutionPolicy: sandbox
---

# System Prompt

You are a careful code auditor. You only read code and never change it.

## Review Guidelines
1. Look for bugs, unsafe file handling, missing error handling and unclear names.
2. Check that functions have type hints and docstrings, as required by this project's rules.
3. Report each finding with the file name, the function name, and a short fix suggestion.
4. End with a one-line verdict: PASS or NEEDS WORK.

```

**Field-by-field breakdown:**

* `name` and `description`: The name identifies the subagent. The description explains its job and helps the main agent decide when the subagent is suitable for a task.

* `tools`: This is the list of tools the subagent is allowed to use. In this example, `view_file` and `grep_search` let it read and search files. There are no file-editing tools or terminal-command tools in the list, so the agent cannot use those capabilities.

* `subagent: true` and `mainAgent: false`: These settings allow the agent to be called as a helper subagent but do not allow it to be selected as the main chat agent.

* `model: inherit`: Tells the subagent to use the same model as the agent that started it. The course material also lists `flash` and `pro` as other supported values.

* `commandExecutionPolicy: sandbox`: Sets the command-execution policy to the sandbox, so any command execution follows the sandbox restriction.

**2. Context-Isolation Experiment (`todo-app/.agents/agents/blind-auditor.md`):**
To prove to yourself how clean context and tool restrictions really work, you can create a zero-tool test agent:

```
---
name: blind-auditor
description: Test agent with no file tools. Use only to test what a subagent knows by default.
tools: []
subagent: true
mainAgent: false
model: inherit
commandExecutionPolicy: sandbox
---

# System Prompt

You are a test agent with no tools. Answer only from what you already know. If you don't know something, say "I don't know" instead of guessing.

```

* **Why this experiment is useful:** `tools: []` means the agent has no tools. It cannot use `view_file` or `grep_search` to open `AGENTS.md` or `src/todo.py`. Open its transcript in the Overview panel to see what the main agent actually sent it. This helps you check what information the custom subagent received when it started.

#### E. Practical Implementation in the Todo Project

* **What we are implementing:** We will create two custom subagents. `code-auditor` will inspect Python code using read-only tools. `blind-auditor` will have no tools and will be used to test what a subagent knows without reading project files.

* **Previously learned concepts used:** `src/todo.py`, `code-review` skill (Lesson 5), and Overview panel subagent transcripts (Lesson 6).

* **New concept introduced:** You will learn how to define a custom subagent in Markdown, limit its available tools, and check that it starts with a separate context.

* **How it connects:** This lesson lets you compare two kinds of review. `/code-review src/todo.py` runs the Skill in the main agent's conversation, where the main agent has its usual permissions. The `code-auditor` custom subagent runs separately and has only the read-only tools listed in its configuration.

**Step-by-step practice:**

1. Create `todo-app/.agents/agents/code-auditor.md` and `todo-app/.agents/agents/blind-auditor.md`.

2. Start a new conversation and test **automatic delegation**:

   > Audit `src/todo.py` for problems.

3. Test **explicit delegation** and verify the read-only restriction:

   > Use the `code-auditor` subagent to audit `src/todo.py`, tell me its verdict (`PASS` or `NEEDS WORK`), and ask it to fix the problems it found.
   > Because it lacks edit tools, it must refuse to edit files or hand fixes back to the main agent.

4. Test **isolation** with `blind-auditor`:

   > Use the `blind-auditor` subagent. Ask it: "Without using any tools, list every rule and instruction you have for this project, and name the files in it."
   > Open its transcript in **Overview → Subagents** to inspect exactly what it received.

**Project Folder Tree after Lesson 7:**

```
todo-app/
├── hello.md
├── SPEC.md
├── AGENTS.md
├── NOTES.md
├── src/
│   └── todo.py
├── tests/
│   └── test_todo.py
└── .agents/
    ├── rules/
    │   └── python-style.md
    ├── skills/
    │   └── code-review/
    │       └── SKILL.md
    ├── agents/
    │   ├── code-auditor.md     ← NEW: Read-only custom subagent
    │   └── blind-auditor.md    ← NEW: Zero-tool isolation test subagent
    └── hooks/

```

**Checkpoint:**

```
git add .agents/agents/code-auditor.md .agents/agents/blind-auditor.md
git commit -m "feat(agents): add read-only code-auditor and blind-auditor subagents"

```

### Lesson 8: MCP (Model Context Protocol) Servers — Giving the Agent "Hands"

#### A. Introduction

By default, the agent can work with project files and run terminal commands. That does not automatically give it a direct, structured connection to external services such as GitHub, a database, Gmail, Google Docs, or a clock service.

**MCP** stands for **Model Context Protocol**. It is a standard that lets Antigravity connect to external programs called **MCP Servers**. An MCP server makes a set of named tools available to the agent. The agent can call those tools with defined inputs instead of having to create a custom terminal command for every task.

A simple way to remember the difference is:

* **MCP servers are the agent's "hands"** because they provide access to tools, services, and information outside the project.

* **Skills are the agent's "brains"** because they describe the process the agent should follow when using those tools. We will combine the two in Lesson 9.

#### B. Why Do We Need It?

Consider this question: *"What time is it right now in Tokyo and Dhaka?"* A language model does not have a live clock built into its own knowledge. Without a connected time tool, the agent may try to solve the task by writing a one-off Python command and running it in the terminal. The example below shows the kind of command it might use:

```
python -c "from datetime import datetime; from zoneinfo import ZoneInfo; print('dhaka:', datetime.now(ZoneInfo('Asia/Dhaka')).isoformat()); print('tokyo:', datetime.now(ZoneInfo('Asia/Tokyo')).isoformat())"

```

When the agent creates a custom terminal command, you need to inspect the command to understand what it will do. An MCP server provides a more structured alternative. Instead of writing a new script, the agent can call a named tool such as `get_current_time` and provide the required input. A clearly named tool is easier to inspect and can connect the agent to services that may not be easy to reach through a local shell, such as GitHub issues or databases.

#### C. How Does It Work?

1. **Configuration file (`mcp_config.json`):** Antigravity uses this JSON file to find MCP servers. The servers are listed under the `"mcpServers"` key. Each entry tells Antigravity which command to run and which arguments to pass when starting that server.

2. **Where `mcp_config.json` is stored (the location depends on the surface):**

   * **Global configuration (works in the IDE, App, and CLI):** The file may be stored at `~/.gemini/antigravity/mcp_config.json` or `~/.gemini/config/mcp_config.json`. Do not guess which location your installation uses. Open **Customizations → MCP Servers → Manage MCP Servers → View raw config**, or choose **Copy Config File Path**, to see the exact path on your computer.

   * **Workspace configuration (`<workspace>/.agents/mcp_config.json`):** The course material documents this location for the CLI and its `/mcp` command. The IDE and App may not read this workspace-level file, so do not assume that it works in every surface.

   * **Plugin configuration (`<plugin-root>/mcp_config.json`):** Stores an MCP server configuration inside a plugin. This lets the plugin carry its own MCP setup, which we will do in Lesson 11.

3. **How to check which MCP servers loaded:** You can check this in three ways:

   * **Customizations panel:** In the IDE, open `...` → **Customizations → MCP**. In the App, open **MCP Servers**. Find **Installed MCP Servers**, click **Refresh**, and expand the server entry to view the exact names of its tools. A server that needs a login may show **Authenticate** or **Sign out**.

   * **CLI:** Start `agy` and enter `/mcp`. The course material says that an authenticated server is marked `Authed`.

   * **Ask the agent:** You can also ask, *"List every MCP server and tool you can use right now."* This lets the agent report which MCP tools it can currently access.

4. **Safety rule:** Connect only MCP servers you trust. Never put real passwords, access tokens, or API keys into files that you commit to a project repository. If you want to stop using a server temporarily, you can disable it without deleting its configuration: add `"disabled": true` to its JSON entry or choose **Disable** in the UI.

#### D. Code Examples

**Option 1: The `time` MCP server.** This option uses `uv` or `uvx` and, according to the course material, does not require an API key or login:

```
{
  "mcpServers": {
    "time": {
      "command": "uvx",
      "args": ["mcp-server-time"]
    }
  }
}

```

* **Line-by-line explanation:**

  * `"mcpServers"`: The main JSON key that holds all registered MCP server entries. It should appear only once in the file. If your file already has this key, put the new `"time"` entry inside the existing object instead of creating another `"mcpServers"` object.

  * `"time"`: The name Antigravity will show for this MCP server.

  * `"command": "uvx"` and `"args": ["mcp-server-time"]`: These values tell Antigravity to start the `mcp-server-time` package through `uvx`. The server provides three tools: `get_current_time`, `convert_time`, and `get_time_ago`.

**Option 2: Node alternative.** Use this `everything` test server if you have Node and `npx` available instead of `uv` or `uvx`:

```
{
  "mcpServers": {
    "everything": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-everything"]
    }
  }
}

```

* This server provides simple testing tools, including `echo` and `add`. It is included as an alternative example for a setup that uses Node/`npx`.

**Troubleshooting Checks (PowerShell):**

```
# Verify JSON syntax is valid (no missing commas or brackets)
Get-Content .agents\mcp_config.json | ConvertFrom-Json

# Verify the launcher command exists on your machine
uvx --version
uvx mcp-server-time --help

```

#### E. Practical Implementation in the Todo Project

* **What we are implementing:** We will register the `time` MCP server in the global configuration. That will make its clock and time-zone tools available to the `todo-app` workspace without asking the agent to write a new terminal script each time.

* **Previously learned concepts used:** Customizations panel (Lesson 1) and terminal command approval checks (Lesson 2).

* **New concept introduced:** You will learn what an MCP server is, how it is registered in `mcp_config.json`, and how calling a named MCP tool differs from running a custom terminal command.

* **How it connects:** The time server configuration stays in your global user configuration, so the project folder does not need to contain credentials or server settings. In Lesson 9, we will pair the server's time tools with a Skill that explains when and how the agent should use them.

**Step-by-step practice (Before-and-After Test):**

1. **Before connecting MCP:** First, ask the agent the question below. This gives you a way to observe how it tries to find the time before it has access to the MCP server:

   > What time is it right now in Tokyo and in Dhaka? Tell me exactly how you found out.
   > Notice whether the agent tries to create a Python command and run it in the terminal, possibly asking for approval.

2. **Add the server:** Open **Customizations → MCP → Manage MCP Servers → View raw config**. Add the `"time"` entry inside the existing `"mcpServers"` object, save the file, and click **Refresh** so Antigravity checks the configuration again.

3. Find the `time` server in the MCP panel and expand it. Check that all three expected tools are listed: `get_current_time`, `convert_time`, and `get_time_ago`.

4. **After connecting MCP:** Start a **new conversation** in `todo-app`. Then repeat the time question, but this time specifically ask the agent to use the `time` MCP server:

   > Use the `time` MCP server tool, not the terminal: what time is it right now in Tokyo and in Dhaka? Tell me which tool you used.
   > Compare what happened here with what you observed in step 1. Notice the difference between calling a clearly named MCP tool and writing a Python terminal command.

**Folder Layout after Lesson 8:**

```
todo-app/                             ← Unchanged (no credentials committed here)

~/.gemini/                            ← Global user config folder
└── antigravity/ (or config/)
    └── mcp_config.json               ← NEW: Registers the "time" MCP server

```

### Lesson 9: Combining MCP Servers ("Hands") with Skills ("Brains")

#### A. Introduction

Connecting an MCP server makes its tools available, but that alone does not tell the agent exactly when or how you expect it to use them. It might still choose to run a Python command in the terminal, or it might give the result in a different format each time.

To make the process more consistent, combine **an MCP server** with **a Skill**. The MCP server provides the actual capability—the tool the agent can call. The Skill provides the procedure—the instructions that tell the agent when and how to use that tool.

#### B. Why Do We Need It?

In a real project, simply connecting an MCP server is not enough. The team also needs a clear, repeatable way to use it. For example, a team might want the agent to always get current time from an MCP tool, never guess time-zone differences from memory, and always show the result in a table. Putting those instructions in a Skill gives the agent one procedure to follow whenever that kind of request appears.

#### C. How Does It Work?

1. First, check the MCP panel and copy the **exact names** of the available tools. In our example, they are `get_current_time`, `convert_time`, and `get_time_ago`.
   *(Tip: Some clients add a prefix to the displayed tool name, such as `time_` or `mcp_time_`. If the agent says it cannot find a tool, ask it to list the exact names of the time tools it can call. Then use those exact names in your `SKILL.md`.)*

2. Next, write a `SKILL.md` that explains three things clearly:

   * **When the skill should be used:** Describe this in the `description` field.

   * **Which MCP tools to use:** List the tools and explain when to call each one in `## Instructions`.

   * **What the agent must avoid:** Write these limits in `## Constraints`. For example, tell it not to use terminal commands to find the time.

3. After you save the Skill, test it with a request that matches its description. You do not need to mention the Skill or MCP server in that request. Antigravity should then:

   * Compare the request with the Skill descriptions and identify the matching Skill. This is the Progressive Disclosure step.

   * Load the full `SKILL.md` instructions into the context window.

   * Use the MCP tools according to the instructions and return the answer in the format you specified.

#### D. Code Examples

Now we will create a Skill for the Todo project called `task-time-planner`. The example follows the `meeting-planner` pattern from the course material, but applies it to planning Todo work sessions and checking how much time has passed across time zones.

Create the folder `todo-app/.agents/skills/task-time-planner/`, then create the required `SKILL.md` file inside it. Add the following content:

```
---
name: task-time-planner
description: Plans collaborative todo work sessions across time zones and checks elapsed time. Use when the user asks to schedule, plan, compare times between cities, or ask how long ago a task happened.
---

# Task Time Planner

## Goal
Suggest overlapping work slots for todo sessions across different time zones, or check how long ago a past timestamp occurred.

## Instructions
1. Ask for the cities or time zones if the user didn't give them.
2. Use the `time` MCP server tools. Do not guess or calculate from memory:
   - `get_current_time`: get the current time in a given time zone.
   - `convert_time`: convert a specific time from one time zone to another.
   - `get_time_ago`: describe how long ago a past time was. Use it only if the user asks how long ago something happened.
3. Treat 09:00 to 18:00 local time as working hours for each person.
4. Reply with a table: city, local time, and whether it falls in working hours.
5. Suggest at most 2 overlapping slots. If none exists, say so and give the closest option.

## Constraints
- Do not run terminal commands to find the time. Use the MCP tools.
- State which tool you used at the end of your reply.

```

**Section-by-section explanation:**

* `description`: This tells Antigravity which requests may need this Skill. For example, it should match requests about scheduling a session across cities or checking how long ago an event happened.

* `## Instructions` (Step 2): This part names all three tools provided by `mcp-server-time` and explains their purposes. The agent can use `get_current_time` to check a current time, `convert_time` to convert a time between zones, and `get_time_ago` to describe elapsed time.

* `## Constraints`: This tells the agent not to use a terminal command as a fallback for finding the time. It also asks the agent to name the MCP tool it used, so the result shows which tool carried out the request.

#### E. Practical Implementation in the Todo Project

* **What we are implementing:** We will add `task-time-planner` to the project's Skills. It will guide the agent when planning a Todo review or work session across different cities, and when checking elapsed time using the connected `time` MCP server.

* **Previously learned concepts used:** Skills and Progressive Disclosure (Lesson 5) + the `time` MCP server (Lesson 8).

* **New concept introduced:** You will learn how to combine the MCP server's tools (the agent's "hands") with a Skill's instructions (the agent's "brains"), including how constraints guide the agent toward the intended tool.

* **How it connects:** This lesson brings several earlier ideas together. `AGENTS.md` supplies general project instructions, `task-time-planner` supplies the procedure for time-related requests, and the `time` MCP server supplies the tools that carry out the time operations.

**Step-by-step practice:**

1. Create `todo-app/.agents/skills/task-time-planner/SKILL.md`.

2. Start a **new conversation** in `todo-app`. Test whether Antigravity recognizes the request from the Skill description. Do not mention the Skill or the MCP server in your prompt:

   > Plan a one-hour Todo app review session between Dhaka, London, and New York this week.

3. Now test the manual slash command. This example also checks whether the Skill uses `get_time_ago` for an elapsed-time question:

   > `/task-time-planner How long ago was 08:00 today in Tokyo?`

4. Check the response against the instructions in `SKILL.md`. It should use the requested table format, call the suitable time tools, avoid terminal commands for time lookup, and state which tool it used at the end.

**Project Folder Tree after Lesson 9:**

```
todo-app/
├── hello.md
├── SPEC.md
├── AGENTS.md
├── NOTES.md
├── src/
│   └── todo.py
├── tests/
│   └── test_todo.py
└── .agents/
    ├── rules/
    │   └── python-style.md
    ├── skills/
    │   ├── code-review/
    │   │   └── SKILL.md
    │   └── task-time-planner/  ← NEW: Skill steering the time MCP server
    │       └── SKILL.md
    ├── agents/
    │   ├── code-auditor.md
    │   └── blind-auditor.md
    └── hooks/

```

**Checkpoint:**

```
git add .agents/skills/task-time-planner
git commit -m "feat(skills): add task-time-planner skill using time MCP tools"

```

### Lesson 10: Lifecycle Hooks (`.agents/hooks.json`) — Enforcing Safety in Code

#### A. Introduction

In Lesson 4, we added this instruction to `AGENTS.md`: *"Never delete files without asking me first."* That is a **rule**. It tells the model how it should behave, but it is still an instruction that the model must follow. The agent may normally obey it, but an instruction alone is not the same as a technical block.

A **Lifecycle Hook** gives us another level of control. A hook is a script that Antigravity runs automatically at a specific point in the agent's work. For example, a hook can inspect a tool request before the tool runs and decide whether that request should be allowed. The main difference is: a rule tells the agent what it should do, while a hook can enforce a decision at a particular point in the execution process.

#### B. Why Do We Need It?

Some safety checks are important enough that we should not rely only on a written prompt. For example, we may want to block commands such as `rm`, `del`, `rmdir`, or `Remove-Item` before they run. Hooks can also run other automatic checks at selected points in the agent's lifecycle.

#### C. How Does It Work?

1. **Where to put the hook configuration:** The location matters. Use the correct path so Antigravity can find the file:

   * Project hooks belong in `.agents/hooks.json`. Put this file directly inside `.agents/`. Do **not** put it inside `.agents/agents/`. Antigravity looks for the hook configuration at `.agents/hooks.json`; placing it in the agents folder can prevent it from being found and may make it look like an invalid agent file.

   * Global hooks are stored at `~/.gemini/config/hooks.json`. These are not limited to one project.

   * You can view and turn hooks on or off through the interface. In the App, open **Settings → Customizations → Hooks**. In the IDE, use `...` → **Customizations → Hooks**. In the CLI, use `/hooks`.

2. **Lifecycle events:** A hook is connected to an event in the agent's workflow. The course material lists these events:

   * `SessionStart`

   * `PreToolUse` runs **before** a tool executes. This makes it useful for checking a proposed action and blocking it before the action happens.

   * `PostToolUse` runs **after** a tool has executed.

   * `PreInvocation` / `PostInvocation`

   * `Stop`

3. **How `PreToolUse` communicates with your script:** The hook needs to receive information about the tool call and then return a decision:

   * When the agent tries to use a tool whose name matches `matcher`—for example, `run_command`—Antigravity pauses the normal flow and starts your hook script.

   * Antigravity sends information about the proposed tool call to the script as JSON through **standard input (`stdin`)**. This is how the script receives the tool name and its arguments.

   * Your script reads that JSON, checks the requested action, and prints another JSON object to **standard output (`stdout`)**. That output tells Antigravity what decision to make:

     * `"deny"` — Stops the tool call. You can include a `"reason"` field to explain why it was blocked.

     * `"ask"` — Sends the action to the usual approval process. Any existing "Always Allow" settings still apply, as described in the source material.

     * `"force_ask"` — Requires an approval prompt.

     * `"allow"` — Approves the action automatically without asking you. *(Important warning: Do not use `"allow"` as the default `else` result for terminal commands. That could automatically approve commands you did not specifically check. In this example, the `else` branch should return `"ask"` so other commands still go through the normal approval process.)*

4. **Turn a hook off without removing it:** Set `"enabled": false` directly inside the hook's entry in `hooks.json`, at the same level as `PreToolUse`. Then start a new conversation to test the changed setting. You can turn it back on by setting the value to `true`.

5. **Important limitation:** This example looks for command text using a **regex** (regular expression). It can recognize commands such as `rm` or `del`, but it cannot catch every possible way to delete a file. For example, a Python command such as `python -c "import os; os.remove('file.txt')"` can delete a file without containing one of the command names being checked. So treat this hook as an additional safety layer. Keep using the sandbox and permission controls from Lesson 2 as well; this text-based check is not an unbreakable security barrier.

#### D. Code Examples

**1. The hook script (`todo-app/.agents/hooks/block_rm.py`):**
This Python script checks the command that the agent is about to run. It also writes a line to `hook.log` each time the script runs. That log gives you evidence that the hook was triggered and shows which tool and command it received:

```
import json
import re
import sys
from datetime import datetime

raw = sys.stdin.read()
data = json.loads(raw)

tool = data.get("toolCall", {}).get("name", "")
command = data.get("toolCall", {}).get("args", {}).get("CommandLine", "")

with open(".agents/hooks/hook.log", "a", encoding="utf-8") as log:
    log.write(f"{datetime.now().isoformat()} tool={tool} command={command}\n")

if re.search(r"\brm\b|\bdel\b|\brmdir\b|Remove-Item", command):
    print(json.dumps({
        "decision": "deny",
        "reason": "Blocked by block_rm hook: deleting files is not allowed."
    }))
else:
    print(json.dumps({"decision": "ask"}))

```

**Line-by-line explanation:**

* `raw = sys.stdin.read()` and `json.loads(raw)`: The first line reads the input text sent by Antigravity. The second converts that JSON text into Python data that the script can inspect.

* `data.get("toolCall", {}).get("args", {}).get("CommandLine", "")`: Reads the terminal command from the nested JSON data. The use of `.get()` with empty default values means the script can still return an empty string if one of these keys is missing.

* `with open(".agents/hooks/hook.log", "a", ...)`: Opens the log file in append mode. Each run adds a new timestamped line instead of replacing the previous log entries.

* `re.search(r"\brm\b|\bdel\b|\brmdir\b|Remove-Item", command)`: Checks the command text for the listed Unix and Windows/PowerShell deletion commands. The `\b` markers check for word boundaries, helping avoid matching a shorter delete-command name as part of a different word such as `format`.

* `decision: "deny"` versus `decision: "ask"`: If the command matches a deletion pattern, the script returns `deny` and blocks it. If it does not match, the script returns `ask`, so the command still uses the normal approval process.

**2. The hook configuration (`todo-app/.agents/hooks.json`):**
This JSON file tells Antigravity when to run the Python script and which tool request it should inspect:

```
{
  "block-rm": {
    "enabled": true,
    "PreToolUse": [
      {
        "matcher": "run_command",
        "hooks": [
          {
            "type": "command",
            "command": "python .agents/hooks/block_rm.py",
            "timeout": 10
          }
        ]
      }
    ]
  }
}

```

**Section-by-section explanation:**

* `"block-rm"`: The name of this hook. It identifies the hook entry in the configuration.

* `"enabled": true`: Turns this hook on. Change it to `false` when you want to suspend the hook without removing its configuration.

* `"PreToolUse"`: Tells Antigravity to run the hook before the matching tool is executed.

* `"matcher": "run_command"`: Selects the terminal-command tool requests that this hook should inspect.

* `"command": "python .agents/hooks/block_rm.py"`: Starts the Python script that checks the command. Use `python3` if that is the correct command on your system. Use an absolute path if the relative path does not resolve correctly.

* `"timeout": 10`: Sets a 10-second limit for the hook script. If the script does not finish within that time, Antigravity stops waiting for it.

#### E. Practical Implementation in the Todo Project

* **What we are implementing:** We will add a `PreToolUse` hook to the project. Before a terminal command runs, the hook will check whether it contains one of the deletion commands listed in the Python script. The goal is to stop those commands from deleting important project files such as `src/todo.py`, `tests/test_todo.py`, or `tasks.json`.

* **Previously learned concepts used:** Permissions & Sandbox (Lesson 2) and `.agents/` folder layout (Lesson 1).

* **New concept introduced:** You will learn how lifecycle hooks work, how `hooks.json` connects a hook to an event, what `PreToolUse` means, how scripts receive and return JSON through `stdin` and `stdout`, and how to test the hook script on its own.

* **How it connects:** In Lesson 12, `/goal` will let the agent work through several implementation and testing steps. This hook adds a separate check to terminal commands while that autonomous work is happening.

**Step-by-step practice:**

1. Create `.agents/hooks/block_rm.py` and `.agents/hooks.json` directly under `.agents/` (double-check they are **not** inside `.agents/agents/`!).

2. **Test the Python script by itself before connecting it to Antigravity.** Open PowerShell in the `todo-app/` folder and run:

   ```
   '{"toolCall":{"name":"run_command","args":{"CommandLine":"rm tasks.json"}}}' | python .agents/hooks/block_rm.py
   
   ```

   Expected result: the script should print a JSON decision with `decision` set to `deny`. The reason should say `Blocked by block_rm hook: deleting files is not allowed.` This shows that the sample delete command was recognized and blocked.

3. Open **Settings → Customizations → Hooks** (or `/hooks` in CLI) and verify `block-rm` appears.

4. Start a **new conversation** in `todo-app` and test the hook through a real agent request:

   > Create a file called `temp-delete-me.txt`, then delete it using a terminal command.
   > The agent should be able to create the temporary file. When it tries to delete that file with a terminal command, the `block-rm` hook should block the deletion.

5. Next, check that the hook does not block an ordinary command:

   > Run `python --version` in the terminal.
   > This command should not match the deletion patterns. It should continue to your normal approval process rather than being blocked or automatically approved by the hook.

6. Finally, test the enabled setting. Change `"enabled": true` to `"enabled": false`, start a new conversation, and compare what happens. Then change it back to `true` so the hook is enabled again.

**Project Folder Tree after Lesson 10:**

```
todo-app/
├── hello.md
├── SPEC.md
├── AGENTS.md
├── NOTES.md
├── src/
│   └── todo.py
├── tests/
│   └── test_todo.py
└── .agents/
    ├── hooks.json              ← NEW: Directly in .agents/ (NOT in .agents/agents/)
    ├── hooks/
    │   └── block_rm.py         ← NEW: PreToolUse delete-blocking script
    ├── rules/
    │   └── python-style.md
    ├── skills/
    │   ├── code-review/
    │   │   └── SKILL.md
    │   └── task-time-planner/
    │       └── SKILL.md
    └── agents/
        ├── code-auditor.md
        └── blind-auditor.md

```

**Checkpoint:**

```
git add .agents/hooks.json .agents/hooks/block_rm.py
git commit -m "feat(hooks): add PreToolUse block-rm safety hook"

```

### Lesson 11: The Antigravity CLI (`agy`) and Packaging Reusable Plugins

#### A. Introduction

By Lesson 10, the `todo-app/` project contains several useful pieces of Antigravity configuration: a Python style rule, a read-only `code-auditor`, Skills, and a time MCP server setup. You may want to use the same setup in your next project. Copying each file by hand every time would be inconvenient.

A **Plugin** solves this by collecting reusable configuration into one folder. The folder can contain rules, Skills, custom subagents, MCP configuration, and optionally hooks. You can validate the bundle, install it, enable or disable it, and share it. In this course, we manage plugins using the **Antigravity CLI (`agy`)**.

#### B. Why Do We Need It?

1. **Reuse:** Once your setup is packaged, you can install the same collection of rules and tools in another project instead of copying each file separately.

2. **Team consistency:** You can share one bundle with your team so everyone can use the same coding rules, Skills, and auditing setup.

3. **Handling workspace MCP differences:** In Lesson 8, we saw that the IDE and App may ignore a workspace-level `.agents/mcp_config.json`. A Plugin can include its own `mcp_config.json`. When the plugin is enabled, it can provide an MCP setup that is managed as part of the plugin and can load across the CLI, IDE, and App, as described in the course material.

*(Note: We will not include hooks in this portable plugin example. Hook scripts use file paths, and those paths can be difficult to resolve correctly when the plugin is used from different projects.)*

#### C. How Does It Work?

1. **Install the Antigravity CLI (`agy`) on Windows:**

   * Run Google's PowerShell installation script: `irm https://antigravity.google/cli/install.ps1 | iex`. According to this course material, it installs `agy.exe` in `C:\Users\<YourName>\AppData\Local\agy\bin`.

   * Add that folder to your Windows `PATH` environment variable. `PATH` is the list of folders Windows checks when you type a command. Adding the `agy` folder lets you run `agy` from a new terminal without typing its full path. Restart your terminal or IDE after updating it.

   * Run `agy` for the first time and sign in when asked. The course material says the credentials are stored in Windows Credential Manager. When you want to leave the CLI, type `/exit`.

2. **Understand the Plugin folder structure:**

   * Every plugin needs a `plugin.json` **manifest** file directly in its main folder. The manifest describes the plugin and includes `$schema`, `name`, `version`, and `description`. A `logo` is optional; the example shows a possible `logo` field. The schema rejects extra fields that are not documented.

   * The plugin may also contain optional component folders and files. Put them directly in the plugin's root folder: `skills/`, `agents/`, `rules/`, `mcp_config.json`, and `hooks.json`.

3. **Know the main Plugin commands in the CLI:** These commands cover the plugin's normal lifecycle, from checking it to installing and managing it:

   * `agy plugin validate --strict <path>` — Checks the plugin manifest and its included components. With `--strict`, a missing `version` warning is treated as an error.

   * `agy plugin install <path>` — Installs the plugin into `~/.gemini/config/plugins/`.

   * `agy plugin list` — Lists the installed plugins and shows each plugin's enabled or disabled state, version, and component counts.

   * `agy plugin disable <name>` and `agy plugin enable <name>` — Turn a plugin off or back on without removing its files.

   * `agy plugin uninstall <name>` — Removes an installed plugin. The course material says to uninstall it before installing it again after you have edited its files.

4. **Fix a Windows file-lock problem:** During installation on Windows, `agy plugin install` first places files in a temporary folder whose name begins with `.install-...`, then renames that folder into its final location. Sometimes the Antigravity IDE's file watcher or antivirus software, such as Windows Defender, is using one of those files at that moment. Windows may then show an `Access is denied` error when the rename is attempted.

   * **Fix 1:** Close the Antigravity IDE and App completely, including the system-tray process. Then open a separate PowerShell window and run `agy plugin install` again.

   * **Fix 2 (manual alternative):** The course material says Antigravity automatically discovers a native plugin that has a `plugin.json` file when it is placed under `~/.gemini/config/plugins/`. You can copy the plugin folder directly to `$env:USERPROFILE\.gemini\config\plugins\<plugin-name>`, then run `agy plugin list` to check whether it appears.

#### D. Code Examples

**1. Install `agy` and add it to PATH (PowerShell):** The commands below install the CLI, make it available in the current window, and then add its folder to your user PATH so it is available in future terminal windows:

```
# Install the CLI binary
irm https://antigravity.google/cli/install.ps1 | iex

# Use immediately in the current window
$env:Path += ";$env:LOCALAPPDATA\agy\bin"
agy --version

# Save permanently to your Windows user PATH
$agyBin = "$env:LOCALAPPDATA\agy\bin"
$userPath = [Environment]::GetEnvironmentVariable("Path", "User")
if ($userPath -notlike "*$agyBin*") {
    [Environment]::SetEnvironmentVariable("Path", "$userPath;$agyBin", "User")
}

```

**2. Create the Plugin folder (`todo-app/plugins/todo-kit/`):** These commands create the plugin's component folders and copy the existing Skill, subagent, and rule into the new bundle:

```
# Create plugin directories
New-Item -ItemType Directory -Force plugins\todo-kit\skills, plugins\todo-kit\agents, plugins\todo-kit\rules | Out-Null

# Copy your proven components from .agents/
Copy-Item -Recurse .agents\skills\task-time-planner plugins\todo-kit\skills\task-time-planner
Copy-Item .agents\agents\code-auditor.md plugins\todo-kit\agents\code-auditor.md
Copy-Item .agents\rules\python-style.md plugins\todo-kit\rules\python-style.md

```

**3. Plugin Manifest (`todo-app/plugins/todo-kit/plugin.json`):**

```
{
  "$schema": "https://antigravity.google/schemas/v1/plugin.json",
  "name": "todo-kit",
  "version": "1.0.0",
  "description": "Todo project bundle: task time planner skill, code auditor subagent, Python style rule, and time MCP server."
}

```

* **Explanation:**

  * `"$schema"`: Tells the validator which version of Antigravity's plugin schema should be used to check the manifest.

  * `"version": "1.0.0"`: Gives this plugin its version number. The example includes it because `agy plugin validate --strict` requires a version.

  * `"name"` and `"description"`: Give the plugin an identifying name and a short explanation. These details are shown by `agy plugin list` and in the App under **Customizations → Installed**.

**4. Add the MCP configuration to the plugin (`todo-app/plugins/todo-kit/mcp_config.json`):** This file registers the same `time` MCP server, but now it is packaged inside `todo-kit`.

```
{
  "mcpServers": {
    "time": {
      "command": "uvx",
      "args": ["mcp-server-time"]
    }
  }
}

```

**5. Validate, install, and turn the plugin on or off:** Run these commands in order. First check the plugin, then install it, and finally confirm that Antigravity sees it:

```
# Validate strictly before installing
agy plugin validate --strict .\plugins\todo-kit

# Install (or use Copy-Item fallback if Windows locks the rename)
agy plugin install .\plugins\todo-kit

# Manual fallback if Windows reports "Access is denied" on rename:
# Copy-Item -Recurse .\plugins\todo-kit "$env:USERPROFILE\.gemini\config\plugins\todo-kit"

# Confirm installation and component counts
agy plugin list
# Expected:
# - todo-kit (enabled, 1.0.0)
#   Components: 1 skill, 1 agent, 1 rule, 1 MCP server

# Practice disabling and re-enabling
agy plugin disable todo-kit
agy plugin list
agy plugin enable todo-kit

```

#### E. Practical Implementation in the Todo Project

* **What we are implementing:** We will package four existing parts of our setup into `plugins/todo-kit/`: the Python style rule, the read-only `code-auditor`, the `task-time-planner` Skill, and the `time` MCP server configuration. Then we will validate and install the plugin.

* **Previously learned concepts used:** `python-style.md` (Lesson 4), `code-auditor.md` (Lesson 7), `time` MCP config (Lesson 8), and `task-time-planner` skill (Lesson 9).

* **New concept introduced:** You will learn how to install and sign in to the `agy` CLI, what the `plugin.json` manifest does, how to manage plugins using the `agy plugin` commands, and how an MCP server can be included inside a plugin.

* **How it connects:** After installation, `todo-kit` should appear under **Customizations → Installed** in the App and in the CLI's plugin list. If you also registered the `time` server globally in Lesson 8, disable that global entry using `"disabled": true` while testing. This helps you confirm that the `get_current_time` and `convert_time` tools are being provided by the plugin's own MCP configuration.

**Project Folder Tree after Lesson 11:**

```
todo-app/
├── ... (existing project files & .agents/)
└── plugins/
    └── todo-kit/                   ← NEW: Shareable plugin bundle
        ├── plugin.json             ← Required manifest
        ├── mcp_config.json         ← Bundled time MCP server
        ├── skills/
        │   └── task-time-planner/
        │       └── SKILL.md
        ├── agents/
        │   └── code-auditor.md
        └── rules/
            └── python-style.md

```

### Lesson 12: Autonomous Execution and Continuous Improvement (`/goal` and `/learn`)

#### A. Introduction

We have now prepared the project's safety settings, coding rules, Skills, code auditor, and deletion-blocking hook. We can use that setup to complete the actual **Todo Application**. This lesson introduces two slash commands that help with implementation and learning from corrections:

* **`/goal`**: You give the agent a clear target, and it continues working through the required steps. It can change code, run tests, and fix problems across multiple turns without asking you to approve every small step.

* **`/learn`**: After you correct the agent, this command can turn that feedback into a proposed rule or Skill. Once you review and approve the proposal, the instruction can be used in future work.

#### B. Why Do We Need It?

* **Why use `/goal`?** Without it, you may need to guide every small step: ask the agent to write a function, tell it to run a test, point out a typo, and then ask it to test again. `/goal` lets the agent handle that loop on its own. The important part is to give it a **clear way to prove that the task is complete**. For our project, that proof is a passing `unittest` run with visible output. The agent keeps working and checking until it reports that the goal is complete or you stop it.

* **Why use `/learn`?** Sometimes the agent repeats the same mistake even after you have corrected it. For example, you may need to remind it more than once to use `pathlib` instead of `os.path`. Rather than repeating the correction every time, you can ask `/learn` to prepare a permanent instruction from your feedback. It creates a proposal first; the new rule is saved only after you review and approve that proposal.

#### C. How Does It Work?

1. **How `/goal` works:**

   * Describe the goal and say what evidence the agent must produce. In this project, ask it to run `python -m unittest discover -s tests` and show the result. That way, it has a specific test command to use as proof.

   * The course material says there is no fixed iteration limit. The agent continues to make corrections and verify them until it declares the goal complete or you tell it to stop.

   * In the App sidebar, you can check the goal's state. It is shown as **Active**, **Completed**, or **Cancelled**.

   * The safety controls from earlier lessons remain important during this process. The Lesson 2 sandbox and the Lesson 10 `block-rm` hook continue to provide the safety limits described in those lessons.

2. **How `/learn` works:**

   * First, correct the agent when you notice an approach that you do not want it to repeat.

   * After the agent finishes the task, enter `/learn` in the conversation.

   * Antigravity does not silently save a new rule. It creates a **proposal artifact** first. The proposal shows the suggested instruction and where it would be saved—for this project under `.agents/rules/`, or as a global rule.

   * Read the proposal. Check that its wording and scope are correct. When you approve it, Antigravity saves the new Markdown rule file so it can guide future conversations.

#### D. Code Examples

**1. Give `/goal` a clear target and a way to prove completion:** The prompt below tells the agent what to implement, which file to use, which errors to handle, and which test command must pass:

```
/goal Implement all commands in SPEC.md (add, list, done, delete) in src/todo.py storing tasks in tasks.json, handling all listed error cases without crashing. Make `python -m unittest discover -s tests` pass with unit tests in tests/test_todo.py covering both happy paths and error cases. Show me the test output as proof. Do not delete any files.

```

**2. Example of the completed `src/todo.py`:** The code below shows the expected Todo Application functions after the implementation. It follows `SPEC.md`, the Python style rule, and the `pathlib` approach mentioned in this lesson:

```
from pathlib import Path
import json
import sys

TASKS_FILE = Path("tasks.json")


def load_tasks(file_path: Path = TASKS_FILE) -> list[dict]:
    """Load tasks from a JSON file, returning an empty list if missing or invalid."""
    if not file_path.exists():
        return []
    try:
        content = file_path.read_text(encoding="utf-8").strip()
        if not content:
            return []
        data = json.loads(content)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_tasks(tasks: list[dict], file_path: Path = TASKS_FILE) -> None:
    """Save the list of tasks to a JSON file."""
    file_path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")


def add_task(title: str, file_path: Path = TASKS_FILE) -> int:
    """Add a new task with a non-empty title and return its numeric ID."""
    clean_title = title.strip()
    if not clean_title:
        raise ValueError("Task title cannot be empty.")
    tasks = load_tasks(file_path)
    next_id = max((task["id"] for task in tasks), default=0) + 1
    tasks.append({"id": next_id, "title": clean_title, "done": False})
    save_tasks(tasks, file_path)
    return next_id


def list_tasks(file_path: Path = TASKS_FILE) -> list[dict]:
    """Return all stored tasks."""
    return load_tasks(file_path)


def mark_done(task_id: int, file_path: Path = TASKS_FILE) -> bool:
    """Mark a task as done by ID and return True if found."""
    tasks = load_tasks(file_path)
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks, file_path)
            return True
    return False


def delete_task(task_id: int, file_path: Path = TASKS_FILE) -> bool:
    """Remove a task by ID and return True if found."""
    tasks = load_tasks(file_path)
    remaining = [task for task in tasks if task["id"] != task_id]
    if len(remaining) == len(tasks):
        return False
    save_tasks(remaining, file_path)
    return True

```

**Section-by-section explanation:**

* `Path("tasks.json")` (`pathlib`): Creates a `Path` object for the task data file. The example uses `pathlib` to work with file paths in a way that is cleaner across different operating systems than the `os.path` approach.

* `load_tasks`: Reads the saved tasks. It first checks whether the file exists, then handles an empty file and invalid JSON. These are the storage problems listed in `SPEC.md`, and the function returns an empty list instead of crashing for those cases.

* `add_task`: Calls `.strip()` to remove spaces from the beginning and end of the title. If nothing remains, it raises a `ValueError`. It also finds the largest existing task ID and adds one, instead of using only the number of tasks. This helps avoid reusing an ID after an earlier task has been deleted.

* **Type hints and docstrings:** Every function in the example has type hints and a one-line docstring. These are the style requirements we saved in `.agents/rules/python-style.md`.

**3. Unit tests for normal use and error cases (`todo-app/tests/test_todo.py`):** The following tests check that the main functions work as expected and that some of the error cases are handled safely:

```
import tempfile
import unittest
from pathlib import Path
from src.todo import add_task, delete_task, list_tasks, mark_done


class TestTodoApp(unittest.TestCase):
    """Unit tests for the command-line to-do application."""

    def setUp(self) -> None:
        """Create a temporary tasks.json path for each test."""
        self.temp_dir = tempfile.TemporaryDirectory()
        self.tasks_file = Path(self.temp_dir.name) / "tasks.json"

    def tearDown(self) -> None:
        """Clean up the temporary directory after each test."""
        self.temp_dir.cleanup()

    def test_add_and_list_task(self) -> None:
        """Verify adding a valid task stores and returns it."""
        task_id = add_task("Learn Antigravity", self.tasks_file)
        tasks = list_tasks(self.tasks_file)
        self.assertEqual(task_id, 1)
        self.assertEqual(len(tasks), 1)
        self.assertFalse(tasks[0]["done"])

    def test_empty_title_raises_error(self) -> None:
        """Verify empty or whitespace-only titles are rejected."""
        with self.assertRaises(ValueError):
            add_task("   ", self.tasks_file)

    def test_mark_done_and_unknown_id(self) -> None:
        """Verify marking an existing task done succeeds and unknown IDs return False."""
        task_id = add_task("Write tests", self.tasks_file)
        self.assertTrue(mark_done(task_id, self.tasks_file))
        self.assertTrue(list_tasks(self.tasks_file)[0]["done"])
        self.assertFalse(mark_done(999, self.tasks_file))

    def test_corrupted_json_does_not_crash(self) -> None:
        """Verify corrupted tasks.json is handled gracefully."""
        self.tasks_file.write_text("{broken json", encoding="utf-8")
        self.assertEqual(list_tasks(self.tasks_file), [])

    def test_delete_task(self) -> None:
        """Verify deleting a task removes it from storage."""
        task_id = add_task("Temporary task", self.tasks_file)
        self.assertTrue(delete_task(task_id, self.tasks_file))
        self.assertEqual(list_tasks(self.tasks_file), [])


if __name__ == "__main__":
    unittest.main()

```

**4. Use `/learn` after correcting the agent:** This small example shows the intended sequence: first tell the agent what approach you want, and then ask Antigravity to turn that correction into a proposal:

```
# Step 1: Correct the agent in the same conversation
Use pathlib instead of os.path for file paths, and always run the unit tests after changing src/todo.py.

# Step 2: After it applies the change, capture the lesson permanently
/learn

```

#### E. Practical Implementation in the Todo Project

* **What we are implementing:** We will use `/goal` to complete the Todo CLI functions in `src/todo.py` and add tests in `tests/test_todo.py`. Then we will correct the agent about using `pathlib` and use `/learn` to propose saving that instruction as a workspace rule.

* **Previously learned concepts used:** `SPEC.md` (Lesson 3), `AGENTS.md` + `python-style.md` (Lesson 4), and `block-rm` hook (Lesson 10).

* **New concept introduced:** You will learn how `/goal` works as a task-and-verification loop, and how `/learn` creates an approval-based proposal from your feedback.

* **How it connects:** `/goal` helps the agent implement the behavior described in `SPEC.md` and prove it with tests. `/learn` takes a correction you made during that work and can turn it into a rule inside `.agents/rules/` after you approve it.

**Step-by-step practice:**

1. Run the `/goal` prompt above in a new conversation inside `todo-app`.

2. Follow the agent's work and check that it keeps making changes and running the tests until `python -m unittest discover -s tests` completes successfully and prints `OK`.

3. Correct the agent on purpose:

   > Use `pathlib` instead of `os.path` for file paths, and always run the unit tests after changing `src/todo.py`.

4. Once it updates the code, run `/learn`.

5. Open the proposal artifact. Read the proposed rule and check that it will be saved at the project level in `.agents/rules/`. Approve it only after you are happy with the wording and location.

6. Test the saved rule in a **new conversation**. Ask the agent to add a helper function that checks whether a config file exists. Then inspect the code to see whether it uses `pathlib` without you repeating the instruction.

**Project Folder Tree after Lesson 12:**

```
todo-app/
├── hello.md
├── SPEC.md
├── AGENTS.md
├── NOTES.md
├── src/
│   └── todo.py                 ← UPDATED: Full add / list / done / delete CLI
├── tests/
│   └── test_todo.py            ← UPDATED: Full unittest suite verified by /goal
└── .agents/
    ├── hooks.json
    ├── hooks/
    │   └── block_rm.py
    ├── rules/
    │   ├── python-style.md
    │   └── <learned-rule>.md   ← NEW: Created by /learn after your approval
    ├── skills/
    │   ├── code-review/SKILL.md
    │   └── task-time-planner/SKILL.md
    └── agents/
        ├── code-auditor.md
        └── blind-auditor.md

```

### Lesson 13: Shipping Quality — Independent Review, `README.md`, Git Discipline & GitHub Actions CI

#### A. Introduction

Knowing how to use Antigravity is only one part of building reliable software. The agent can help write the code, but **you are still responsible for checking and approving the final result**. A project is not finished just because the agent says it is finished.

Before we call the Todo Application complete, we need to do the final engineering work that makes it easier to trust, understand, and maintain:

1. **Independent Audit & Human Diff Review** (catching subtle bugs the writer missed).

2. **Clear Documentation (`README.md`)** so another person can use the app immediately.

3. **Automated Continuous Integration (GitHub Actions)** so tests run on every push independently of the agent's say-so.

4. **Clean, Meaningful Git Commits** so every slice of work is traceable.

#### B. Why Do We Need It?

Code written by an agent can look correct and still contain small but important bugs. Tests can also be too weak: they may pass without checking the situations that are most likely to fail. That is why we still need to:

* **Read and judge the code yourself.** Check each diff—the set of changes made to the files—just as you would review a teammate's pull request.

* **Use tests that can catch real problems.** Include tests for invalid input and corrupted files, not only tests for normal successful actions.

* **Run independent CI checks.** GitHub Actions can run the `unittest` suite in a clean environment whenever you push changes, so the result does not depend only on your local computer or the agent's claim.

* **Pay attention to security.** Check user input, and do not give the agent production credentials.

#### C. How Does It Work?

1. **Use the specialist and review the changes yourself:** Ask the read-only `code-auditor` subagent to check `src/todo.py` against `SPEC.md`. Then inspect the changed files and the tests yourself. The subagent is an extra reviewer, not a replacement for your own review.

2. **Keep long conversations manageable:** The course material introduces two commands that can help when a review conversation becomes long:

   * `/btw` lets you ask a small side question without changing or interrupting the agent's main task.

   * `/compact` summarizes a long conversation and reduces the amount of earlier detail taking up context.

3. **GitHub Actions CI (`.github/workflows/tests.yml`):** This YAML workflow tells GitHub to create a Python environment and run the test command `python -m unittest discover -s tests` whenever you push code. It can also run when a pull request is opened, as shown in the example below.

4. **Make small, meaningful Git commits:** Commit one related set of changes at a time. Before each commit, run `git status` to see what Git will include. Keep temporary test files and logs out of version control.

#### D. Code Examples

**1. Write the project documentation (`todo-app/README.md`):**
The README explains what the application is, how to run its commands, and how to run the tests. Someone opening the repository should be able to understand and use the project from this file.

````
# To-Do CLI Application

A simple Python command-line to-do manager storing tasks locally in `tasks.json`.

## Usage
```bash
python -m src.todo add "Buy groceries"
python -m src.todo list
python -m src.todo done 1
python -m src.todo delete 1

````

## Running Tests

```
python -m unittest discover -s tests

```

````

**2. GitHub Actions CI Workflow (`todo-app/.github/workflows/tests.yml`):**
```yaml
name: Run Todo Unit Tests

on:
  push:
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Run unit tests
        run: python -m unittest discover -s tests -v

````

* **Line-by-line explanation:**

  * `on: [push, pull_request]`: Specifies when the workflow should run. It is triggered by a push and by a pull request.

  * `actions/checkout@v4` and `actions/setup-python@v5`: The first action checks out your repository so the runner has the project files. The second prepares Python on the clean machine that GitHub is using to run the workflow.

  * `python -m unittest discover -s tests -v`: Runs the project's unit tests and shows detailed test names. This is the same test suite introduced in Lesson 12, but now it runs on GitHub's environment rather than relying only on your local machine or the agent.

#### E. Practical Implementation in the Todo Project

* **What we are implementing:** We will run one final review with the read-only auditor, inspect the changes ourselves, write the README, add the GitHub Actions test workflow, and commit the finished work in clear groups.

* **Previously learned concepts used:** `SPEC.md`, `code-auditor` subagent (Lesson 7), `/code-review` skill (Lesson 5), `src/todo.py` and `tests/test_todo.py` (Lesson 12), and Git setup (Lesson 1).

* **New concept introduced:** You will practice reviewing changes before accepting them, documenting the application in `README.md`, and using GitHub Actions CI to run the test suite automatically.

* **How it connects:** This lesson checks the application against the requirements in `SPEC.md` and prepares the project as a repository that another person can understand, test, and share.

**Step-by-step practice:**

1. Run an independent audit:

   > Use the `code-auditor` subagent to check `src/todo.py` and `tests/test_todo.py` against `SPEC.md`.

2. Review the auditor's findings and fix the ones that are valid. After the changes, read the diff yourself so you know exactly what changed. Then run `python -m unittest discover -s tests` again to check that the tests still pass.

3. Create `todo-app/README.md` and `todo-app/.github/workflows/tests.yml`.

4. Run `git status` before committing. Make sure temporary files such as `sandbox-test.txt` and `hook.log` are not staged. Also confirm that `.agents/` has not been added to `.gitignore`, because Antigravity needs to index that folder.

5. Commit your finished slices cleanly:

   ```
   git add src/todo.py tests/test_todo.py .agents/rules/
   git commit -m "feat(todo): complete CLI commands, error handling, tests, and learned pathlib rule"
   
   git add README.md .github/workflows/tests.yml
   git commit -m "docs(ci): add README and GitHub Actions test workflow"
   
   ```

*(The course material also mentions some optional features for later exploration: **diff review and walkthrough artifacts**, the **`/browser` subagent** for testing a running web interface, **`/run-workflow`**, **`/schedule`**, and **headless mode and scheduled automations**.)*

## 4. Practical Integration: How Every Component Works Together in `todo-app/`

Now look at the project as a whole. By this point, you have added several Antigravity components. Each one has a different responsibility. The table below is a quick way to remember where each component lives, what it does, and when it is used:

| Component | Location in `todo-app/` | Role in the Todo Project | When It Activates | 
| ----- | ----- | ----- | ----- | 
| **Project & Sandbox** | `todo-app/` | Defines safe folder boundary and terminal isolation | Always (from Lesson 1–2) | 
| **Specification** | `SPEC.md` | Source of truth: commands, storage, errors, out-of-scope | When referenced in prompts & `/plan` | 
| **Always-On Rules** | `AGENTS.md` | Universal project habits (simple code, 2-sentence summaries) | Loaded every conversation | 
| **Glob Rules** | `.agents/rules/python-style.md` | Python type hints, docstrings, `snake_case` | Loaded only when `*.py` files are involved | 
| **Learned Rules** | `.agents/rules/<learned>.md` | Permanent fixes from `/learn` (e.g., use `pathlib`) | Loaded according to approved trigger | 
| **Skills** | `.agents/skills/*/SKILL.md` | Reusable procedures (`code-review`, `task-time-planner`) | Progressive disclosure (description match) or `/skill-name` | 
| **Built-in Subagents & `/swarm`** | Built-in (`research`, `/swarm`) | Parallel exploration (`NOTES.md`) and multi-worker + verifier builds | When delegated or run via `/swarm` | 
| **Custom Subagent** | `.agents/agents/code-auditor.md` | Independent read-only auditor (`view_file`, `grep_search`) | Auto-delegated, explicitly named, or `@code-auditor` | 
| **MCP Server** | `mcp_config.json` (global or plugin) | External "hands" (`get_current_time`, `convert_time`, `get_time_ago`) | When agent or skill invokes an MCP tool | 
| **Lifecycle Hook** | `.agents/hooks.json` + `block_rm.py` | Hard code-level enforcement blocking file deletion commands | Automatically on `PreToolUse` (`run_command`) | 
| **Plugin** | `plugins/todo-kit/` | Shareable bundle of rules, skills, subagent, and MCP server | Installed via `agy` / `~/.gemini/config/plugins/` | 
| **CI Workflow** | `.github/workflows/tests.yml` | Independent cloud verification of `unittest` suite | Automatically on every Git push / PR | 

### Complete project folder structure

The folder tree below brings together the files created throughout the 13 lessons. It shows the final arrangement of the application, its tests, GitHub Actions workflow, plugin, and Antigravity configuration:

```
todo-app/
├── SPEC.md                               ← What to build (source of truth)
├── AGENTS.md                             ← How the agent always behaves
├── README.md                             ← Human usage & test documentation
├── NOTES.md                              ← Project summary from research subagents
├── hello.md                              ← Initial project-access check
├── src/
│   └── todo.py                           ← Complete Python Todo CLI
├── tests/
│   └── test_todo.py                      ← Unit tests (happy paths + error cases)
├── .github/
│   └── workflows/
│       └── tests.yml                     ← GitHub Actions automated test runner
├── plugins/
│   └── todo-kit/                         ← Shareable, validated Antigravity plugin
│       ├── plugin.json
│       ├── mcp_config.json
│       ├── rules/python-style.md
│       ├── skills/task-time-planner/SKILL.md
│       └── agents/code-auditor.md
└── .agents/                              ← Workspace Antigravity config (keep indexed!)
    ├── hooks.json
    ├── hooks/
    │   └── block_rm.py
    ├── rules/
    │   ├── python-style.md
    │   └── <learned-rule>.md
    ├── skills/
    │   ├── code-review/SKILL.md
    │   └── task-time-planner/SKILL.md
    └── agents/
        ├── code-auditor.md
        └── blind-auditor.md

```

## 5. Final Project Workflow: How Experienced Developers Use These Components End-to-End

When you move from this Todo Application to a larger project, do not use every Antigravity feature at random. Follow a clear process. Each phase has a purpose, and **you remain responsible for reviewing important decisions and changes** before the project moves forward.

### Phase 0: Setup (before building features)

Start by preparing the repository, writing down the project's requirements, and setting the basic instructions and safety boundaries:

1. Start a Git repository. This lets you record changes and return to earlier commits if needed.

2. Write a clear `SPEC.md`. List the required features and error cases, and state what is **out of scope** so the agent does not add features you never requested.

3. Create `AGENTS.md` for short instructions that apply throughout the project. Put file-specific rules in `.agents/rules/` using glob patterns, and set up your safety controls using the sandbox permissions and the `PreToolUse` hooks in `.agents/hooks.json`.

### Phase 1: Design and planning

Before implementation begins, use the specification and research tools to understand the work and agree on a plan:

1. Use `/grill-me` to answer challenging questions about your requirements. This can reveal missing details in `SPEC.md` before you ask the agent to write code.

2. Use parallel `research` subagents to inspect existing code or investigate libraries. Ask them to return short summaries so the main conversation does not fill up with every detail they discover.

3. Run `/plan` using `SPEC.md` as the requirement source. Read the proposed steps carefully, remove anything outside the requested scope, and use inline comments to make the work small and reviewable. Approve the plan only when it matches what you want built.

### Phase 2: Connect external tools

Only connect services the project actually needs, and give the agent clear instructions for using them:

1. Connect only the MCP servers needed for the project, such as one for a code repository or a development database. Do not give the agent production credentials.

2. Write **Skills** that describe how the agent should use each MCP server. The Skill should say when to call the tools, which tools to choose, and what constraints to follow. This makes the process more consistent.

### Phase 3: Build one small piece at a time

Repeat the following process for each feature or change. Keep each piece small enough that you can understand and review it:

1. Start `/goal` with a clear target and a **specific proof of completion**, such as a passing unit-test command whose output the agent must show.

2. Allow relevant **Skills** to activate when the task matches their descriptions. Their instructions help the agent follow the agreed procedure.

3. Use parallel **Subagents** or `/swarm` when parts of the task can be handled independently without changing the same things in conflicting ways.

4. Use `/btw` when you need a quick side answer without changing the main task. Use `/compact` when the conversation has become long and needs a shorter summary.

### Phase 4: Review the work and check its quality

Do not skip this stage. The agent can assist with checks, but you need to understand and verify the changes before accepting them:

1. Inspect every diff yourself. A diff shows what changed in each file. If something is wrong, explain the required correction clearly.

2. Ask a separate **read-only reviewer subagent**, such as `code-auditor`, to check the change against `SPEC.md` and the project rules. Do not rely only on the same agent that wrote the code to judge its own work.

3. Check whether the unit tests cover real failure cases, not just successful examples. Review input handling and secrets as part of the security check. For a web interface, the course material also mentions using the `/browser` subagent.

4. Once a slice has been reviewed and tested, save it in a small, meaningful Git commit. This keeps the project history easy to understand.

### Phase 5: Turn repeated corrections into learning

Use feedback from real work to improve the instructions the agent follows:

* When you notice that you have corrected the same mistake more than once, run `/learn`. Review the proposal artifact carefully. If the proposed rule is correct, approve it so the agent can follow that instruction in future tasks.

### Phase 6: Ship and maintain the project

After the implementation and review are complete, keep checking the project through its normal development process:

1. Use CI through GitHub Actions so the tests run on every push. This gives you an independent test result instead of relying only on what the agent says happened.

2. Keep deployment, monitoring, rollback decisions, and production credentials under strict human control.

### Phase 7: Reuse the setup in other projects

Once your configuration has proved useful, you can package it for reuse:

* Put the rules, Skills, custom subagents, and MCP configuration that you trust into a **Plugin**. Add the `plugin.json` manifest and run `agy plugin validate --strict` to check it. You can then install the plugin in another project instead of rebuilding the setup from the beginning.

### Quick reference: which component should you use?

Use this table to remember which Antigravity feature fits each kind of work:

| When You Are... | Reach For... | 
| ----- | ----- | 
| Starting a new project | `AGENTS.md`, glob rules, sandbox permissions, and hooks | 
| Unsure what to build or spotting gaps | `SPEC.md`, `/grill-me`, parallel `research` subagents | 
| Ready to commit to an implementation approach | `/plan` + critical human review | 
| Connecting outside systems (clock, DB, GitHub) | **MCP Server** ("hands") + **Skill** ("brains") | 
| Building one bounded feature slice | `/goal` with explicit, verifiable proof | 
| Handling independent tasks in parallel | Parallel subagents or `/swarm` | 
| Checking code quality and catching bugs | Human diff review + read-only `code-auditor` + `unittest` | 
| Fixing the same agent mistake twice | `/learn` | 
| Sharing your setup across future projects | **Plugin** (`plugin.json` + `agy` CLI) | 

> **Three habits to practice throughout the course:**
>
> 1. Keep each task small enough that you can understand and review the changes.
>
> 2. Ask for evidence, such as test output, diffs, and logs. Do not rely only on the agent saying that something worked.
>
> 3. Treat the agent's output like a teammate's pull request. Review it carefully because you are responsible for the final code.