from .helpers import C, L, Q

SQL = C("sql-dbms", "SQL & DBMS", "database", "#0f766e",
    "Design and query relational databases: tables, keys, SELECT, joins, aggregation, normalisation and transactions.", [
    L("Database Concepts and Relational Model",
      "Understand what a DBMS does and how tables, rows, columns and keys fit together.",
      """A database is an organised collection of data, and a Database Management System (DBMS) such as MySQL, PostgreSQL, SQLite or Oracle stores it, protects it and answers queries. A relational database organises data into tables made of rows (records) and columns (attributes).

A primary key uniquely identifies each row in a table and cannot be NULL. A foreign key is a column that refers to the primary key of another table, which creates a relationship and keeps data consistent (referential integrity).

SQL (Structured Query Language) is the standard language for defining tables (DDL: CREATE, ALTER, DROP), changing data (DML: INSERT, UPDATE, DELETE), querying it (SELECT) and controlling access (DCL: GRANT, REVOKE).""",
      """CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE,
    city TEXT DEFAULT 'Coimbatore'
);

CREATE TABLE enrollments (
    id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    course TEXT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(id)
);

INSERT INTO students (id, name, email) VALUES (1, 'Asha', 'asha@example.com');
INSERT INTO enrollments (id, student_id, course) VALUES (1, 1, 'Python');""",
      "Banks, hospitals, schools and online shops keep their records in relational databases so that data stays accurate and consistent.",
      "Design tables for a library with books, members and loans, and choose a primary key for each one.",
      ["Tables hold rows and columns.", "A primary key uniquely identifies a row.", "A foreign key links to another table's primary key.", "SQL groups: DDL, DML, DQL and DCL."],
      "dbms and sql basics primary key foreign key relational model",
      [Q("What does a primary key guarantee?", "Each row is uniquely identifiable", "Faster joins only", "Data is encrypted", "Duplicates are allowed", "A primary key is unique and not NULL."),
       Q("What does a foreign key do?", "Links a row to a row in another table", "Sorts the table", "Deletes duplicates", "Encrypts a column", "It enforces referential integrity between tables."),
       Q("Which SQL statement creates a new table?", "CREATE TABLE", "MAKE TABLE", "NEW TABLE", "BUILD TABLE", "CREATE TABLE is a DDL statement.")],
      "sql"),
    L("Querying with SELECT, WHERE and ORDER BY",
      "Retrieve exactly the rows and columns you need.",
      """`SELECT` chooses columns and `FROM` names the table. `WHERE` filters rows using comparisons (`=`, `<>`, `<`, `>`), `AND`, `OR`, `NOT`, `IN`, `BETWEEN` and `LIKE` for patterns (`%` matches any text). `ORDER BY` sorts the result (`ASC` by default, or `DESC`), `LIMIT` restricts the number of rows and `DISTINCT` removes duplicates.

NULL means unknown, so you must test it with `IS NULL` or `IS NOT NULL`; `= NULL` never matches.

The logical order of evaluation is FROM, WHERE, SELECT, ORDER BY, which is why you cannot use a column alias created in SELECT inside the WHERE of the same query in most databases.""",
      """SELECT name, city, marks
FROM students
WHERE marks >= 60
  AND city IN ('Coimbatore', 'Chennai')
  AND name LIKE 'A%'
ORDER BY marks DESC
LIMIT 5;

SELECT DISTINCT city FROM students;

SELECT name FROM students WHERE email IS NULL;""",
      "Every search screen, report and dashboard runs SELECT queries behind the scenes to filter and sort records.",
      "Write a query that lists the five highest-scoring students from a given city, sorted by score, excluding those without an email.",
      ["WHERE filters rows; ORDER BY sorts.", "LIKE with % matches patterns.", "Use IS NULL, not = NULL.", "LIMIT and DISTINCT trim results."],
      "sql select where order by like limit tutorial",
      [Q("Which clause filters rows before they are returned?", "WHERE", "ORDER BY", "GROUP", "LIMIT", "WHERE keeps only rows that match the condition."),
       Q("How do you test for a missing value?", "column IS NULL", "column = NULL", "column == NULL", "column EMPTY", "Comparisons with NULL using = never succeed."),
       Q("What does LIKE 'A%' match?", "Text starting with A", "Text ending with A", "Text containing exactly one A", "Only the letter A", "% stands for any sequence of characters.")],
      "sql"),
    L("Joins and Relationships",
      "Combine data from several tables using INNER, LEFT and other joins.",
      """Joins combine rows from two tables based on a related column, normally a foreign key matching a primary key. An `INNER JOIN` returns only rows that have a match in both tables. A `LEFT JOIN` returns all rows from the left table and fills the right table's columns with NULL when there is no match, which is useful for finding rows without related data.

Relationships come in three kinds: one-to-one, one-to-many (one customer has many orders) and many-to-many, which needs a junction table (students and courses linked by an enrollments table).

Table aliases (`FROM students s`) shorten queries and are required when a table is joined to itself.""",
      """SELECT s.name, e.course
FROM students s
INNER JOIN enrollments e ON e.student_id = s.id;

-- students who have not enrolled in anything
SELECT s.name
FROM students s
LEFT JOIN enrollments e ON e.student_id = s.id
WHERE e.id IS NULL;""",
      "An online shop joins customers, orders and products to show an order history page.",
      "Write a query that shows each course with the number of students enrolled, including courses with zero students.",
      ["INNER JOIN returns matches only.", "LEFT JOIN keeps all left rows.", "Many-to-many relationships need a junction table.", "Aliases keep queries short."],
      "sql joins inner left right tutorial explained",
      [Q("Which join returns every row from the left table even without a match?", "LEFT JOIN", "INNER JOIN", "CROSS JOIN", "SELF ONLY", "Unmatched right-side columns become NULL."),
       Q("How is a many-to-many relationship usually modelled?", "With a junction table", "With one table only", "With a view", "With an index", "The junction table holds foreign keys to both sides."),
       Q("Which join returns only rows that match in both tables?", "INNER JOIN", "LEFT JOIN", "FULL OUTER only", "UNION", "INNER JOIN drops unmatched rows.")],
      "sql"),
    L("Aggregation, Grouping and Subqueries",
      "Summarise data with COUNT, SUM, AVG, GROUP BY and HAVING.",
      """Aggregate functions calculate one value from many rows: `COUNT`, `SUM`, `AVG`, `MIN` and `MAX`. `GROUP BY` splits rows into groups so the function is applied to each group separately, for example average marks per city.

`WHERE` filters rows before grouping while `HAVING` filters groups after aggregation, so conditions on an aggregate such as `AVG(marks) > 70` belong in HAVING.

A subquery is a query inside another query, for example finding students whose marks exceed the overall average. `COUNT(*)` counts rows while `COUNT(column)` ignores NULLs.""",
      """SELECT city,
       COUNT(*)        AS students,
       ROUND(AVG(marks), 1) AS average_marks
FROM students
GROUP BY city
HAVING AVG(marks) > 70
ORDER BY average_marks DESC;

SELECT name, marks
FROM students
WHERE marks > (SELECT AVG(marks) FROM students);""",
      "Business reports such as monthly sales per region or average rating per product are GROUP BY queries.",
      "Write a query that returns the total sales for each month and only shows months above a chosen amount.",
      ["Aggregates: COUNT, SUM, AVG, MIN, MAX.", "GROUP BY makes one result per group.", "WHERE filters rows; HAVING filters groups.", "Subqueries nest one query in another."],
      "sql group by having aggregate functions subquery tutorial",
      [Q("Which clause filters groups after aggregation?", "HAVING", "WHERE", "ORDER BY", "DISTINCT", "HAVING applies conditions to aggregate results."),
       Q("What does COUNT(*) count?", "All rows in the group", "Only non-NULL values of one column", "Distinct values", "Columns", "COUNT(*) counts rows including those with NULLs."),
       Q("Which function returns the average of a column?", "AVG", "MEAN", "AVERAGE", "MID", "AVG is the standard SQL average aggregate.")],
      "sql"),
    L("Normalisation, Indexes and Transactions",
      "Design clean tables, speed up queries and keep data consistent with ACID transactions.",
      """Normalisation organises tables to remove redundancy. First Normal Form (1NF) needs atomic values with no repeating groups. Second Normal Form (2NF) removes partial dependencies on part of a composite key. Third Normal Form (3NF) removes dependencies between non-key columns. Fewer copies of the same fact means fewer update mistakes.

An index is a data structure (often a B-tree) that lets the database find rows without scanning the whole table. Indexes speed up reads on searched columns but slow down writes and use space.

A transaction groups statements so they succeed or fail together. ACID properties describe reliable transactions: Atomicity (all or nothing), Consistency (rules stay valid), Isolation (transactions do not interfere) and Durability (committed data survives crashes).""",
      """CREATE INDEX idx_students_city ON students(city);

BEGIN TRANSACTION;
UPDATE accounts SET balance = balance - 500 WHERE id = 1;
UPDATE accounts SET balance = balance + 500 WHERE id = 2;
COMMIT;

-- if anything fails before COMMIT:
-- ROLLBACK;""",
      "Banks use transactions so a transfer never removes money from one account without adding it to the other.",
      "Take a single table that stores a customer's name and several phone numbers in one column and redesign it up to 3NF.",
      ["Normalisation reduces redundancy (1NF, 2NF, 3NF).", "Indexes speed up reads but cost write speed.", "A transaction is all or nothing.", "ACID: Atomicity, Consistency, Isolation, Durability."],
      "database normalization 1nf 2nf 3nf indexing acid transactions explained",
      [Q("What does the 'A' in ACID stand for?", "Atomicity", "Availability", "Accuracy", "Authorisation", "Atomicity means a transaction fully happens or not at all."),
       Q("What is the main trade-off of adding an index?", "Faster reads but slower writes and more storage", "Slower reads", "No trade-off", "Loss of data", "Indexes must be maintained on every insert and update."),
       Q("Which normal form requires atomic (indivisible) column values?", "First Normal Form", "Second Normal Form", "Third Normal Form", "Boyce-Codd only", "1NF forbids multi-valued columns and repeating groups.")],
      "sql"),
])

AI = C("artificial-intelligence", "Artificial Intelligence", "brain", "#7c3aed",
    "Explore how intelligent systems work: search, knowledge representation, agents, neural networks and AI ethics.", [
    L("What is Artificial Intelligence?",
      "Understand the goals, types and history of AI.",
      """Artificial Intelligence is the field of building systems that perform tasks normally requiring human intelligence, such as understanding language, recognising images, planning and making decisions. The field was named at the 1956 Dartmouth workshop.

Narrow (weak) AI is designed for one task, for example a spam filter or a chess engine, and all AI in use today is narrow. General AI (AGI), a system with human-level ability across any task, does not exist yet.

AI is the broad field; machine learning is a subset where systems learn patterns from data; deep learning is a subset of machine learning that uses many-layered neural networks. Classical AI also includes rule-based expert systems, search and planning, which need no learning at all.""",
      """# A tiny rule-based "expert system"
def diagnose(symptoms):
    if "fever" in symptoms and "cough" in symptoms:
        return "Possible flu - consult a doctor"
    if "sneezing" in symptoms:
        return "Possible allergy"
    return "No rule matched"

print(diagnose({"fever", "cough"}))
print(diagnose({"sneezing"}))""",
      "Voice assistants, recommendation systems, fraud detection and navigation apps are everyday examples of narrow AI.",
      "List five AI systems you used this week and decide whether each uses rules, machine learning or both.",
      ["AI = machines doing tasks that need human-like intelligence.", "All current AI is narrow AI.", "AI contains ML, which contains deep learning.", "Rule-based systems are AI too."],
      "what is artificial intelligence types narrow general ai history",
      [Q("Which describes all AI systems in use today?", "Narrow AI built for specific tasks", "General human-level AI", "Conscious machines", "Self-aware robots", "AGI has not been achieved."),
       Q("How are deep learning and machine learning related?", "Deep learning is a subset of machine learning", "Machine learning is a subset of deep learning", "They are unrelated", "They are identical", "Deep learning uses multi-layer neural networks within ML."),
       Q("Where was the term 'artificial intelligence' coined?", "The 1956 Dartmouth workshop", "The 1990 Web summit", "The 2012 ImageNet contest", "The 1936 Turing paper", "Dartmouth 1956 is the field's founding event.")],
      "python"),
    L("Intelligent Agents and Search Algorithms",
      "Model an agent and solve problems by searching a state space.",
      """An intelligent agent perceives its environment through sensors and acts through actuators to achieve goals. Examples range from a thermostat to a self-driving car. Environments can be fully or partially observable, deterministic or stochastic, and static or dynamic.

Many AI problems are solved by search through a state space of possible situations. Uninformed search such as breadth-first search (BFS) and depth-first search (DFS) uses no knowledge about the goal. BFS finds the shortest path in terms of steps.

Informed search uses a heuristic, an estimate of the remaining cost. A* search combines the cost so far g(n) with the heuristic h(n) and is optimal when the heuristic never overestimates, which is why it is used for GPS routing and game pathfinding.""",
      """from collections import deque

grid = ["S.#",
        "..#",
        "#.G"]

def bfs(grid):
    rows, cols = len(grid), len(grid[0])
    start = next((r, c) for r in range(rows) for c in range(cols) if grid[r][c] == "S")
    queue, seen = deque([(start, 0)]), {start}
    while queue:
        (r, c), steps = queue.popleft()
        if grid[r][c] == "G":
            return steps
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and (nr, nc) not in seen:
                seen.add((nr, nc))
                queue.append(((nr, nc), steps + 1))
    return -1

print(bfs(grid))   # 4""",
      "Map apps use A* style search to find routes, and game characters use pathfinding to move around obstacles.",
      "Modify the grid and BFS code so it also prints the path taken from S to G.",
      ["An agent senses, decides and acts.", "BFS finds the shortest path in steps.", "A heuristic estimates remaining cost.", "A* uses g(n) + h(n) and is optimal with an admissible heuristic."],
      "intelligent agents bfs dfs a star search algorithm ai explained",
      [Q("What does A* add compared with BFS?", "A heuristic estimate of remaining cost", "A random choice", "A neural network", "A bigger queue", "A* ranks nodes by cost so far plus estimated cost to goal."),
       Q("What is an intelligent agent?", "A system that perceives its environment and acts to reach goals", "Any program with a graphical interface", "A database", "A human operator", "Agents map percepts to actions."),
       Q("Which search guarantees the fewest steps in an unweighted graph?", "Breadth-first search", "Depth-first search", "Random search", "Hill climbing only", "BFS explores level by level.")],
      "python"),
    L("Knowledge Representation and Reasoning",
      "Represent facts and rules so that a machine can draw conclusions.",
      """Knowledge representation stores what a system knows in a form it can reason with. Common forms are logic (propositional and first-order), semantic networks, rules (IF condition THEN conclusion) and ontologies.

Propositional logic uses statements that are true or false combined with AND, OR, NOT and implication. First-order logic adds objects, predicates and quantifiers such as "for all" and "there exists".

A rule-based system has a knowledge base of facts and rules plus an inference engine. Forward chaining starts from known facts and applies rules to derive new ones. Backward chaining starts from a goal and works back to see whether the facts support it.

Probabilistic reasoning, such as Bayes' theorem, handles uncertainty by updating beliefs as evidence arrives.""",
      """rules = [
    ({"has_feathers", "lays_eggs"}, "bird"),
    ({"bird", "can_fly"}, "flying_bird"),
]

facts = {"has_feathers", "lays_eggs", "can_fly"}

changed = True
while changed:                       # forward chaining
    changed = False
    for conditions, conclusion in rules:
        if conditions <= facts and conclusion not in facts:
            facts.add(conclusion)
            changed = True

print(facts)""",
      "Medical decision-support tools and customer-service bots use rules and knowledge graphs, and search engines use knowledge graphs to answer factual questions directly.",
      "Add three new rules to the forward-chaining example and print which conclusions were derived.",
      ["Knowledge can be logic, rules, networks or ontologies.", "Forward chaining goes from facts to conclusions.", "Backward chaining goes from goal to supporting facts.", "Bayes' theorem updates beliefs with evidence."],
      "knowledge representation propositional logic forward backward chaining ai",
      [Q("Which inference method starts from known facts and derives new facts?", "Forward chaining", "Backward chaining", "Random search", "Gradient descent", "Forward chaining applies rules until no new facts appear."),
       Q("What does an inference engine do?", "Applies rules to the knowledge base to reach conclusions", "Stores images", "Trains neural networks", "Compiles code", "It is the reasoning part of a rule-based system."),
       Q("Which tool updates a belief when new evidence arrives?", "Bayes' theorem", "Pythagoras' theorem", "Binary search", "Bubble sort", "Bayes' theorem combines prior belief with evidence.")],
      "python"),
    L("Neural Networks and Deep Learning Basics",
      "See how artificial neurons, layers and backpropagation learn patterns.",
      """An artificial neuron takes several inputs, multiplies each by a weight, adds a bias and passes the sum through an activation function such as ReLU or sigmoid. Layers of neurons form a neural network: an input layer, one or more hidden layers and an output layer. A network with many hidden layers is a deep neural network.

Training adjusts the weights to reduce a loss function that measures prediction error. Backpropagation computes how much each weight contributed to the error, and gradient descent changes the weights in the direction that lowers the loss. One full pass through the training data is an epoch.

Convolutional neural networks (CNNs) are used for images, recurrent networks and transformers for sequences and language.""",
      """import math

def sigmoid(x):
    return 1 / (1 + math.exp(-x))

# one neuron with two inputs
inputs  = [0.5, 0.8]
weights = [0.4, -0.2]
bias    = 0.1

z = sum(i * w for i, w in zip(inputs, weights)) + bias
output = sigmoid(z)
print(round(z, 3), round(output, 3))""",
      "Face unlock, speech recognition and language translation all rely on deep neural networks trained on large datasets.",
      "Change the weights and bias in the example and observe how the neuron's output changes.",
      ["Neuron = weighted sum + bias + activation.", "Layers: input, hidden, output.", "Loss measures error; gradient descent reduces it.", "Backpropagation computes how to adjust weights."],
      "neural networks explained neuron layers backpropagation gradient descent",
      [Q("What is the role of an activation function?", "Adds non-linearity to a neuron's output", "Stores the training data", "Loads the dataset", "Splits data into batches", "Without it the whole network would behave like one linear function."),
       Q("What does gradient descent do?", "Adjusts weights to reduce the loss", "Increases the loss", "Deletes neurons", "Collects data", "It moves the weights downhill on the loss surface."),
       Q("What is an epoch?", "One full pass through the training data", "One neuron", "One prediction", "One layer", "Training usually repeats for many epochs.")],
      "python"),
    L("AI Applications, Ethics and Responsible AI",
      "Learn where AI is used and the risks of bias, privacy and misuse.",
      """AI is applied in healthcare (medical imaging), finance (fraud detection), transport (driver assistance), education (personalised learning), agriculture (crop monitoring) and language tools (translation and chatbots).

AI can also cause harm. Bias appears when training data under-represents groups or reflects past discrimination, so the model repeats it. Privacy concerns arise from collecting personal data. Some models are black boxes whose decisions are hard to explain, which is why explainability matters in areas such as lending and healthcare. Generated content can be misleading, and automation raises questions about jobs.

Responsible AI practice includes diverse and checked data, testing for fairness across groups, protecting privacy, keeping a human in the loop for high-stakes decisions, being transparent that AI is used and monitoring systems after deployment.""",
      """# Simple fairness check: compare approval rate by group
decisions = [
    ("A", True), ("A", True), ("A", False), ("A", True),
    ("B", False), ("B", True), ("B", False), ("B", False),
]

for group in ("A", "B"):
    results = [ok for g, ok in decisions if g == group]
    rate = sum(results) / len(results)
    print(f"Group {group}: approval rate {rate:.0%}")""",
      "Banks, hospitals and employers must test AI for fairness because automated decisions affect people's loans, treatment and careers.",
      "Pick one AI application and write a short list of possible harms and one safeguard for each.",
      ["AI helps in health, finance, transport and education.", "Biased data produces biased models.", "Explainability matters for high-stakes decisions.", "Responsible AI uses fairness checks, privacy and human oversight."],
      "ai ethics bias fairness privacy responsible ai explained",
      [Q("What is a common cause of biased AI results?", "Training data that under-represents some groups", "Using too much electricity", "Slow hardware", "Short variable names", "Models learn the patterns, including unfair ones, in their data."),
       Q("What does 'human in the loop' mean?", "A person reviews or can override important AI decisions", "The AI runs without any checks", "Humans label every pixel", "The AI replaces all staff", "Human oversight reduces the risk of harmful automated decisions."),
       Q("Why is explainability important?", "People need to understand and challenge decisions that affect them", "It makes models smaller", "It speeds up training", "It removes the need for data", "Explainable decisions can be audited and trusted.")],
      "python"),
])

ML = C("machine-learning", "Machine Learning", "bot", "#e11d48",
    "Teach machines to learn from data: supervised and unsupervised learning, model evaluation, feature engineering and scikit-learn.", [
    L("Introduction to Machine Learning",
      "Understand learning from data, the ML workflow and the main learning types.",
      """Machine learning (ML) lets a computer learn patterns from examples instead of following hand-written rules. A model is trained on data and then makes predictions on new data.

There are three main types. Supervised learning uses labelled examples (input and correct answer) for tasks such as predicting house prices (regression) or classifying email as spam or not (classification). Unsupervised learning finds structure in unlabelled data, for instance grouping customers (clustering). Reinforcement learning learns by trial and error from rewards.

The usual workflow is: define the problem, collect and clean data, choose features, split into training and test sets, train a model, evaluate it on unseen data and improve it. The test set must never be used for training, or the score will be overly optimistic.""",
      """from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# hours studied -> exam score
X = [[1], [2], [3], [4], [5], [6], [7], [8]]
y = [35, 42, 50, 58, 64, 72, 79, 88]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
model = LinearRegression().fit(X_train, y_train)

print("Predicted score for 9 hours:", round(model.predict([[9]])[0], 1))
print("R2 on test data:", round(model.score(X_test, y_test), 3))""",
      "Streaming services recommend shows, banks flag fraud and phones suggest the next word, all with models trained on past data.",
      "Collect a small dataset of your own (for example study hours and marks), train a linear regression and predict a new value.",
      ["ML learns patterns from data.", "Supervised = labelled data; unsupervised = unlabelled.", "Regression predicts numbers; classification predicts categories.", "Always evaluate on data the model has not seen."],
      "machine learning explained supervised unsupervised regression classification",
      [Q("Which task is classification?", "Deciding whether an email is spam", "Predicting tomorrow's temperature in degrees", "Estimating a house price", "Forecasting sales", "Classification predicts a category."),
       Q("What distinguishes supervised learning?", "Training data includes the correct answers", "There is no data", "It uses only rewards", "It never needs evaluation", "Labels let the model learn input-output mappings."),
       Q("Why do we keep a separate test set?", "To measure performance on unseen data", "To train faster", "To clean the data", "To increase accuracy artificially", "Testing on training data hides overfitting.")],
      "python"),
    L("Regression and Classification Algorithms",
      "Use linear regression, logistic regression, decision trees and k-nearest neighbours.",
      """Linear regression fits a straight line (or plane) to predict a number, for example price from size. Logistic regression, despite its name, is a classification method that outputs the probability of a class.

A decision tree asks a series of yes/no questions on features to reach a prediction. It is easy to explain but can overfit if it grows too deep. A random forest averages many trees and is usually more accurate and stable.

k-nearest neighbours (k-NN) classifies a point by the majority class among its k closest training points, so feature scaling matters. There is no single best algorithm; try several and compare them with cross-validation.""",
      """from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)

for model in (DecisionTreeClassifier(max_depth=3, random_state=1), KNeighborsClassifier(n_neighbors=5)):
    model.fit(X_train, y_train)
    print(type(model).__name__, round(model.score(X_test, y_test), 3))""",
      "Banks use classification to approve loans, hospitals use it to flag risky scans and shops use regression to forecast demand.",
      "Train a decision tree and a k-NN model on the same dataset and compare their accuracy.",
      ["Linear regression predicts continuous values.", "Logistic regression classifies using probabilities.", "Decision trees are interpretable but can overfit.", "k-NN needs scaled features."],
      "decision tree knn logistic regression scikit-learn tutorial classification",
      [Q("Which algorithm predicts a continuous number?", "Linear regression", "Logistic regression", "k-means", "Apriori", "Linear regression outputs numeric values."),
       Q("What is a risk of a very deep decision tree?", "Overfitting the training data", "Underfitting always", "Slower typing", "Losing labels", "Deep trees memorise noise."),
       Q("Why is feature scaling important for k-NN?", "It uses distances, so large-scale features would dominate", "It removes labels", "It speeds up printing", "It prevents classification", "Unscaled features distort distance calculations.")],
      "python"),
    L("Model Evaluation, Overfitting and Validation",
      "Measure model quality correctly and avoid overfitting.",
      """Overfitting happens when a model memorises the training data, including noise, and fails on new data. Underfitting happens when a model is too simple to capture the pattern. The goal is a model that generalises.

For classification, accuracy is the share of correct predictions but can mislead when classes are imbalanced (99% of transactions are not fraud). The confusion matrix shows true/false positives and negatives. Precision is TP / (TP + FP) and recall is TP / (TP + FN); F1 balances them. For regression, common metrics are mean absolute error (MAE), mean squared error (MSE) and R squared.

Cross-validation splits the data into k folds, trains on k-1 and tests on the remaining one in turn, giving a more reliable estimate than a single split. Regularisation and simpler models reduce overfitting.""",
      """from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

X, y = load_breast_cancer(return_X_y=True)
model = RandomForestClassifier(random_state=0)

print("5-fold CV accuracy:", cross_val_score(model, X, y, cv=5).mean().round(3))

X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)
model.fit(X_train, y_train)
print(classification_report(y_test, model.predict(X_test)))""",
      "A cancer-screening model must be judged on recall as well as accuracy, because missing a real case is far worse than a false alarm.",
      "Create an imbalanced dataset and show why accuracy alone looks good while recall is poor.",
      ["Overfitting = great on training, poor on new data.", "Precision = TP/(TP+FP); recall = TP/(TP+FN).", "Accuracy misleads on imbalanced data.", "Cross-validation gives a reliable estimate."],
      "overfitting underfitting precision recall f1 confusion matrix cross validation",
      [Q("A model scores 99% on training data and 60% on test data. What is likely happening?", "Overfitting", "Underfitting", "Perfect generalisation", "Data leakage prevention", "A large gap between training and test performance signals overfitting."),
       Q("Recall measures which of these?", "The share of real positives that were found", "The share of predictions that were positive", "Overall accuracy", "Training speed", "Recall = TP / (TP + FN)."),
       Q("Why use cross-validation?", "To get a more reliable performance estimate", "To skip testing", "To remove labels", "To make data larger", "Each fold takes a turn as the validation set.")],
      "python"),
    L("Unsupervised Learning: Clustering and Dimensionality Reduction",
      "Find hidden groups and simplify data without labels.",
      """Unsupervised learning looks for structure in data that has no labels. Clustering groups similar items. k-means chooses k centres, assigns each point to the nearest centre and moves the centres to the group's average, repeating until stable. You must choose k, for example with the elbow method or silhouette score.

Dimensionality reduction cuts the number of features while keeping most of the information. Principal Component Analysis (PCA) finds new axes (principal components) that capture the greatest variance, which helps visualisation and removes redundant features.

Anomaly detection finds unusual points such as fraudulent transactions or faulty machines.""",
      """from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler

X, _ = load_iris(return_X_y=True)
X = StandardScaler().fit_transform(X)

labels = KMeans(n_clusters=3, n_init=10, random_state=0).fit_predict(X)
print("Cluster sizes:", [int((labels == k).sum()) for k in range(3)])

X2 = PCA(n_components=2).fit_transform(X)
print("2-D shape:", X2.shape)""",
      "Retailers group customers into segments for targeted offers, and PCA compresses hundreds of measurements into a few that can be plotted.",
      "Cluster a small set of customers by age and spending and describe each group in a sentence.",
      ["Unsupervised learning needs no labels.", "k-means groups points around k centres.", "PCA reduces features while keeping variance.", "Choose k with the elbow or silhouette method."],
      "k means clustering pca dimensionality reduction unsupervised learning",
      [Q("What must you choose before running k-means?", "The number of clusters k", "The labels", "The test set", "The loss function only", "k-means needs k as an input."),
       Q("What does PCA do?", "Reduces the number of features while keeping variance", "Adds labels", "Increases the dataset size", "Trains a classifier", "It projects data onto the directions of greatest variance."),
       Q("Which of these is unsupervised?", "Clustering customers into segments", "Predicting house prices from labelled sales", "Classifying spam with labelled emails", "Training with rewards only", "Clustering finds groups without labels.")],
      "python"),
    L("Feature Engineering, Pipelines and Deployment",
      "Prepare data properly, avoid leakage and package a model.",
      """Models are only as good as their data. Feature engineering prepares inputs: fill or remove missing values, encode categories as numbers (one-hot encoding), scale numeric features and create useful new features such as "age" from a birth date.

Data leakage occurs when information from the test set or the future influences training, producing deceptively good scores. To avoid it, fit scalers and encoders on the training data only. A scikit-learn Pipeline chains preprocessing and the model so the same steps run in training and prediction and leakage is prevented automatically.

After training, a model is saved (for example with joblib) and served from an API so applications can request predictions. In production you monitor accuracy because real-world data drifts over time.""",
      """import joblib
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split

X, y = load_wine(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)

pipe = Pipeline([
    ("scale", StandardScaler()),
    ("model", LogisticRegression(max_iter=1000)),
])
pipe.fit(X_train, y_train)
print("Test accuracy:", round(pipe.score(X_test, y_test), 3))

joblib.dump(pipe, "wine_model.joblib")""",
      "Production ML systems wrap preprocessing and a model in one pipeline and serve it through an API that apps call for predictions.",
      "Build a pipeline with a scaler and a classifier, save it with joblib, then load it in a fresh script and predict.",
      ["Clean, encode and scale features.", "Fit preprocessing on training data only to avoid leakage.", "Pipelines keep training and prediction consistent.", "Monitor deployed models for data drift."],
      "scikit-learn pipeline feature engineering data leakage deploy model",
      [Q("What is data leakage?", "Test or future information influencing training", "Losing a data file", "Slow data loading", "Duplicate columns", "Leakage makes scores unrealistically high."),
       Q("Why use a Pipeline?", "It applies identical preprocessing in training and prediction", "It makes the dataset larger", "It removes the need for a model", "It labels the data", "Pipelines keep steps consistent and prevent leakage."),
       Q("What does one-hot encoding do?", "Turns categories into separate 0/1 columns", "Scales numbers to 0-1", "Removes outliers", "Sorts rows", "Each category becomes its own binary feature.")],
      "python"),
])

DATA_SCIENCE = C("data-science", "Data Science", "bar-chart-3", "#16a34a",
    "Turn raw data into insight: NumPy, pandas, cleaning, visualisation, statistics and storytelling.", [
    L("The Data Science Workflow and NumPy",
      "Understand the data science process and do fast numerical work with NumPy arrays.",
      """Data science combines programming, statistics and domain knowledge to extract insight from data. The typical workflow is: ask a question, collect data, clean it, explore it, model or analyse it, then communicate the results.

NumPy provides the `ndarray`, a fixed-type multi-dimensional array that is far faster than Python lists for numerical work. Operations are vectorised: `a * 2` multiplies every element without a loop. Useful tools include `mean`, `std`, `reshape`, boolean masks (`a[a > 5]`) and broadcasting, which lets arrays of different shapes work together.

Most data science libraries, including pandas and scikit-learn, are built on NumPy.""",
      """import numpy as np

marks = np.array([72, 88, 95, 60, 79])

print("Mean:", marks.mean())
print("Std:", round(marks.std(), 2))
print("Above 75:", marks[marks > 75])

matrix = np.arange(1, 7).reshape(2, 3)
print(matrix * 10)
print(matrix.sum(axis=0))""",
      "Analysts and scientists use NumPy to process millions of sensor readings or exam scores quickly without writing slow loops.",
      "Generate 1,000 random numbers with np.random.normal, then compute their mean, standard deviation and the percentage above the mean.",
      ["Workflow: ask, collect, clean, explore, model, communicate.", "ndarrays are fast, typed arrays.", "Vectorised operations replace loops.", "Boolean masks filter arrays."],
      "data science workflow numpy tutorial arrays vectorization",
      [Q("Why is NumPy faster than Python lists for maths?", "Vectorised operations on typed arrays", "It uses a different language syntax", "It skips memory allocation", "It stores strings only", "Operations run in optimised compiled code."),
       Q("What does marks[marks > 75] return?", "Only the values greater than 75", "A single boolean", "The indexes of the values", "An error", "A boolean mask selects the matching elements."),
       Q("What is broadcasting?", "Combining arrays of different shapes in an operation", "Printing arrays", "Sending data over a network", "Sorting an array", "NumPy stretches smaller arrays to match larger ones.")],
      "python"),
    L("Data Analysis with pandas",
      "Load, inspect, filter and summarise tabular data with DataFrames.",
      """pandas provides the `DataFrame`, a table with labelled rows and columns, and the `Series`, a single column. You can load data with `pd.read_csv("file.csv")` and inspect it with `head()`, `info()` and `describe()`.

Select columns with `df["marks"]`, filter rows with conditions like `df[df["marks"] > 60]`, and add columns with `df["grade"] = ...`. `groupby` splits data into groups and applies a summary: `df.groupby("city")["marks"].mean()`. `merge` joins two DataFrames like a SQL join, and `sort_values` orders rows.

Use `.loc[]` for label-based access and `.iloc[]` for position-based access.""",
      """import pandas as pd

df = pd.DataFrame({
    "name":  ["Asha", "Ravi", "Meena", "Kavin", "Divya"],
    "city":  ["Chennai", "Madurai", "Chennai", "Madurai", "Chennai"],
    "marks": [91, 58, 77, 66, 84],
})

print(df.describe())
print(df[df["marks"] >= 70].sort_values("marks", ascending=False))
print(df.groupby("city")["marks"].mean().round(1))""",
      "Business analysts load sales exports into pandas to find top products, monthly trends and regional performance in minutes.",
      "Load a CSV of your choice, find the five largest values in one column and the average of another column per category.",
      ["DataFrame = table; Series = column.", "Filter with boolean conditions.", "groupby summarises per group.", "loc is label-based; iloc is position-based."],
      "pandas tutorial dataframe groupby filter merge beginners",
      [Q("Which method summarises data per category?", "groupby", "reshape", "append only", "rename", "groupby splits, applies and combines results."),
       Q("What does df.describe() show?", "Summary statistics of numeric columns", "The first five rows", "The column names only", "A chart", "It gives count, mean, std, min, quartiles and max."),
       Q("Which pandas function reads a CSV file?", "pd.read_csv", "pd.open_csv", "pd.load_table_only", "pd.csv", "read_csv loads a CSV into a DataFrame.")],
      "python"),
    L("Data Cleaning and Exploratory Data Analysis",
      "Handle missing values, duplicates and outliers, then explore patterns.",
      """Real data is messy. Data cleaning handles missing values (drop them with `dropna()` or fill them with `fillna()` using the mean, median or a default), removes duplicates (`drop_duplicates()`), fixes data types (`astype`, `pd.to_datetime`) and standardises text (`str.strip().str.lower()`).

Outliers are values far from the rest; investigate them before removing, because they can be errors or genuine, important events. The IQR rule flags points more than 1.5 x IQR beyond the quartiles.

Exploratory Data Analysis (EDA) examines distributions, relationships and anomalies before modelling. Check shape, missing counts, summary statistics, value counts and correlations (`df.corr(numeric_only=True)`). Remember that correlation does not prove causation.""",
      """import pandas as pd
import numpy as np

df = pd.DataFrame({
    "city":  [" Chennai", "chennai ", "Madurai", "Madurai", None],
    "sales": [120, 120, np.nan, 95, 5000],
})

df["city"] = df["city"].str.strip().str.title()
df = df.drop_duplicates()
df["sales"] = df["sales"].fillna(df["sales"].median())

q1, q3 = df["sales"].quantile([0.25, 0.75])
iqr = q3 - q1
outliers = df[df["sales"] > q3 + 1.5 * iqr]

print(df)
print("Outliers:\\n", outliers)""",
      "Before any dashboard or model, analysts spend most of their time cleaning data, because wrong inputs give wrong decisions.",
      "Take a messy dataset, document each problem you find (missing, duplicate, wrong type, outlier) and the fix you chose.",
      ["Clean: missing values, duplicates, types, text.", "Investigate outliers before removing them.", "EDA comes before modelling.", "Correlation is not causation."],
      "data cleaning pandas missing values outliers exploratory data analysis",
      [Q("Which pandas method fills missing values?", "fillna", "dropfill", "replace_nan_only", "complete", "fillna replaces NaN values with a chosen value."),
       Q("Does a high correlation between two variables prove that one causes the other?", "No", "Yes", "Only if above 0.9", "Only for time series", "Correlation does not establish causation."),
       Q("What is the safest first step with an unusual outlier?", "Investigate whether it is an error or genuine", "Always delete it", "Replace it with zero", "Ignore the whole column", "Outliers may be real, important events.")],
      "python"),
    L("Data Visualisation with Matplotlib and Seaborn",
      "Choose the right chart and build clear, honest visualisations.",
      """Charts turn numbers into patterns people can see. Match the chart to the question: a line chart for change over time, a bar chart for comparing categories, a histogram for the distribution of one numeric variable, a scatter plot for the relationship between two variables and a box plot for spread and outliers.

Matplotlib is the foundation library; Seaborn builds attractive statistical charts on top of it. Good charts have a clear title, labelled axes with units, readable fonts and a sensible colour palette. Start bar charts at zero, because a truncated axis exaggerates differences, and avoid 3-D effects and pie charts with many slices.

Every chart should lead the viewer to one clear message.""",
      """import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [120, 135, 128, 160, 182]

fig, ax = plt.subplots(figsize=(6, 3.5))
ax.plot(months, sales, marker="o", color="#6366f1")
ax.set_title("Monthly sales")
ax.set_xlabel("Month")
ax.set_ylabel("Sales (units)")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig("sales.png", dpi=150)""",
      "News organisations and companies communicate trends with charts, and misleading axes can lead audiences to wrong conclusions.",
      "Create a histogram of exam marks and a scatter plot of study hours against marks, each with titles and axis labels.",
      ["Pick the chart type for the question.", "Always label axes and add a title.", "Start bar charts at zero.", "One chart, one message."],
      "matplotlib seaborn data visualization tutorial chart types",
      [Q("Which chart best shows how a value changes over time?", "Line chart", "Pie chart", "Box plot", "Histogram", "Lines show trends across ordered time points."),
       Q("Which chart shows the distribution of one numeric variable?", "Histogram", "Line chart", "Pie chart", "Radar chart", "A histogram bins values to show their distribution."),
       Q("Why should bar charts start at zero?", "A truncated axis exaggerates differences", "It makes the chart faster", "It is required by Matplotlib", "It adds colour", "Bar length must be proportional to the value.")],
      "python"),
    L("Statistics, Hypothesis Testing and Data Storytelling",
      "Use descriptive and inferential statistics to support conclusions and communicate them.",
      """Descriptive statistics summarise data: mean, median, mode, variance and standard deviation. The median resists outliers better than the mean. The normal distribution is the familiar bell curve; roughly 68% of values lie within one standard deviation of the mean and about 95% within two.

Inferential statistics draw conclusions about a population from a sample. In a hypothesis test you state a null hypothesis (no effect), collect data and compute a p-value, the probability of seeing results at least this extreme if the null hypothesis were true. A small p-value (commonly below 0.05) is evidence against the null; it does not prove the effect is large or important. Confidence intervals give a range of plausible values.

Data storytelling presents findings with context: state the question, show the key evidence, explain what it means and recommend an action.""",
      """import numpy as np
from scipy import stats

rng = np.random.default_rng(0)
method_a = rng.normal(70, 8, 40)    # marks using method A
method_b = rng.normal(75, 8, 40)    # marks using method B

t, p = stats.ttest_ind(method_a, method_b)
print("mean A:", method_a.mean().round(1), "mean B:", method_b.mean().round(1))
print("p-value:", round(p, 4))
print("Significant at 0.05" if p < 0.05 else "Not significant")""",
      "Companies run A/B tests to decide whether a new design really improves sign-ups or whether the difference is just chance.",
      "Compare the marks of two groups with a t-test and write a two-sentence conclusion for a non-technical manager.",
      ["Median resists outliers.", "A p-value below 0.05 is evidence against the null, not proof.", "Confidence intervals show a plausible range.", "Tell a story: question, evidence, meaning, action."],
      "statistics hypothesis testing p value t test data storytelling",
      [Q("What does a small p-value indicate?", "The data would be unlikely if the null hypothesis were true", "The null hypothesis is definitely true", "The effect is large", "The sample is too small", "It is evidence against the null, not a measure of effect size."),
       Q("Which measure is least affected by extreme outliers?", "Median", "Mean", "Range", "Sum", "The median depends on the middle value."),
       Q("What is the null hypothesis?", "The assumption that there is no effect or difference", "The result you want to prove", "The largest data value", "A type of chart", "Tests ask whether the data contradicts the no-effect assumption.")],
      "python"),
])

COURSES = [SQL, AI, ML, DATA_SCIENCE]
