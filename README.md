# LangChain_Runnables

This project is part of my learning journey in Generative AI, where I explored **LangChain Runnables** and how they help in building flexible and composable LLM workflows.

Instead of writing everything as one long chain, Runnables allow us to break problems into smaller, reusable steps and connect them in different ways (sequential, parallel, conditional, etc.). This made it much easier for me to understand how real-world AI pipelines are designed.

---

## 📌 What are Runnables?

Runnables are the building blocks in LangChain used to create workflows with LLMs.

They allow you to:

- Chain multiple steps together
- Run tasks in parallel
- Add custom logic (Python functions)
- Apply conditions and branching

👉 In simple terms: **Runnables help you control how data flows through your AI pipeline.**

---

## 🧠 Concepts Covered

### 🔹 1. RunnableSequence

File: `runnable_sequence.py`

- Step 1: Generate a joke about a topic (AI)
- Step 2: Explain that joke

Flow:
Prompt → Model → Parser → Prompt → Model → Parser

👉 Use case: Multi-step workflows where output of one step feeds into the next.

---

### 🔹 2. RunnablePassthrough + Parallel

File: `runnable_passthrough.py`

- Generates a joke
- Runs two operations in parallel:
  - Keeps original joke (passthrough)
  - Generates explanation

👉 Final output contains both joke + explanation.

👉 Use case: When you want to keep original data while adding new processed outputs.

---

### 🔹 3. RunnableParallel

File: `runnable_parallel.py`

- Takes a topic (AI)
- Generates:
  - A Tweet
  - A LinkedIn post

👉 Both run at the same time.

👉 Use case: Multi-platform content generation, independent tasks.

---

### 🔹 4. RunnableLambda

File: `runnable_lambda.py`

- Generates a joke
- Applies a custom Python function (`word_count`)

👉 Output:

- Joke
- Word count

👉 Use case: When you want to integrate custom logic into LLM pipelines.

---

### 🔹 5. RunnableBranch

File: `runnable_branch.py`

- Generates a report (e.g., US vs Iran war)
- Checks length of output
  - If > 300 words → summarize
  - Else → return original

👉 Use case: Conditional workflows based on output.

---

## ⚖️ When to Use What?

| Runnable Type | Use Case                             |
| ------------- | ------------------------------------ |
| Sequence      | Step-by-step workflows               |
| Passthrough   | Keep original data while processing  |
| Parallel      | Run independent tasks simultaneously |
| Lambda        | Add custom Python logic              |
| Branch        | Apply conditions and decision-making |

---

## 🤖 Model Used

- Mistral AI (`mistral-large-latest`)

---

## ⚙️ Setup

1. Clone the repository

2. Install dependencies:

```bash id="a8n2d1"
pip install -r requirements.txt
```

3. Create a `.env` file:

```env id="b3k7x2"
MISTRAL_API_KEY=your_api_key_here
```

---

## ▶️ How to Run

Run any file individually:

```bash id="c9l2m4"
python runnable_sequence.py
python runnable_passthrough.py
python runnable_parallel.py
python runnable_lambda.py
python runnable_branch.py
```

---

## 📊 Expected Output

- **Sequence** → Joke + explanation
- **Passthrough** → Original joke + explanation
- **Parallel** → Tweet + LinkedIn post
- **Lambda** → Joke + word count
- **Branch** → Either summary or original report

---

## 💡 What I Learned

- How to design modular LLM workflows
- Difference between sequential, parallel, and conditional execution
- How to combine AI outputs with custom Python logic
- How to control data flow in real-world AI pipelines
- Why composability is important in building scalable AI systems

This project helped me move beyond simple chains and understand how to build **flexible and reusable AI workflows**.

---

⭐ This is part of my journey in learning Generative AI and building practical AI systems.
