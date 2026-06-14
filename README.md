# Python Programming Projects

## Task 1: To-Do List Manager (`Task1.py`)

- Tasks are stored as dictionaries (with an `id`, `task`, and `done` status) inside a list, so the program can keep track of multiple tasks at once.
- A menu-driven `while` loop keeps running until the user chooses to exit.
- Users can add a new task, which gets appended to the list with a unique ID.
- Users can view all tasks along with their status (Done/Pending).
- Users can mark a task as done, which updates its dictionary entry.
- Users can delete a task, which removes it from the list.
- Separate functions (`add_task`, `view_tasks`, `mark_done`, `delete_task`) handle each operation.
- Input validation prevents empty task names and handles invalid task numbers gracefully.

---

## Task 2: Expense Tracker (`Task2.py`)

- A `while` loop continuously asks the user to enter expense amounts until they type `q` to stop.
- Each valid entry is converted to a float using `float()`.
- A `total` variable accumulates the sum of all entered expenses.
- A `count` variable tracks the number of valid transactions made.
- Negative numbers are rejected using an `if` check.
- Non-numeric inputs are caught using a `try`/`except` block.
- After every successful entry, the running total is printed.
- Once the loop ends, a final summary shows the total number of transactions and the total amount spent.

---

## Task 3: Secure Password Generator (`Task3.py`)

- The program first asks the user for a desired password length (between 1 and 64).
- A loop keeps asking until a valid number is entered, using `try`/`except` for validation.
- A character pool of letters, digits, and punctuation is built using the `string` module.
- The `secrets` module randomly picks characters from this pool to form a cryptographically secure password.
- The password's entropy (in bits) is calculated using `math.log2(pool_size) * length`.
- Based on the entropy value, `if-elif-else` logic classifies the password strength as STRONG, MODERATE, or WEAK.
- The generated password, its length, entropy, and strength rating are printed as the final output.

---

## Task 4: General Knowledge Quiz (`Task4.py`)

- The program asks the user 3 questions one by one, covering astronomy, philosophy, and literature.
- Each answer is cleaned using `.strip().lower()` to remove extra spaces and ignore capitalization differences.
- The cleaned answer is compared to the correct answer using an `if-else` statement.
- A `score` variable, initialized to 0, is incremented by 1 for every correct answer.
- The score remains unchanged for wrong answers.
- After all three questions are answered, the final score out of 3 is printed using an f-string.

The questions used are:
1. What is the nearest star outside our solar system? → *Proxima Centauri*
2. Which philosopher introduced the theory of eternal forms? → *Plato*
3. Who wrote "Critique of Pure Reason"? → *Immanuel Kant*

---

## Requirements

All four projects use only Python's standard library — no external packages need to be installed.

- Python 3.x

---
