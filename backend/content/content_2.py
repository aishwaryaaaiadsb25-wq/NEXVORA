from .helpers import C, L, Q

DSA = C("data-structures", "Data Structures & Algorithms", "network", "#8e44ad",
    "Learn how to organise data and solve problems efficiently: Big-O, arrays, stacks, queues, linked lists, trees and sorting.", [
    L("Complexity and Big-O Notation",
      "Measure how an algorithm's running time and memory grow with input size.",
      """An algorithm is a step-by-step procedure for solving a problem. To compare algorithms we do not time them on one computer; we describe how the number of steps grows as the input size n grows. This is Big-O notation.

Common classes, from fastest to slowest growth, are O(1) constant, O(log n) logarithmic, O(n) linear, O(n log n), O(n^2) quadratic and O(2^n) exponential. We keep only the dominant term and ignore constants, so 3n + 10 is O(n).

Space complexity measures the extra memory used. A good engineer considers both time and space, and chooses the best trade-off for the data size involved.""",
      """def first_item(items):          # O(1)
    return items[0]

def total(items):               # O(n)
    s = 0
    for x in items:
        s += x
    return s

def has_duplicate(items):       # O(n^2)
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                return True
    return False

def has_duplicate_fast(items):  # O(n) time, O(n) space
    seen = set()
    for x in items:
        if x in seen:
            return True
        seen.add(x)
    return False""",
      "Search engines and social networks handle billions of records, so choosing an O(log n) lookup over an O(n) scan is the difference between milliseconds and minutes.",
      "Analyse the Big-O time of a function with two separate (not nested) loops over n items, then of one with a loop inside a loop.",
      ["Big-O describes growth, not exact time.", "Drop constants and lower-order terms.", "O(1) < O(log n) < O(n) < O(n log n) < O(n^2).", "Trade time against memory when designing."],
      "big o notation time complexity explained data structures",
      [Q("What is the time complexity of accessing array element a[i]?", "O(1)", "O(n)", "O(log n)", "O(n^2)", "Indexed access takes constant time."),
       Q("What is 5n + 100 in Big-O?", "O(n)", "O(5n)", "O(100)", "O(n^2)", "Constants and lower-order terms are dropped."),
       Q("Which growth rate is slowest (worst) for large n?", "O(n^2)", "O(n)", "O(log n)", "O(1)", "Quadratic growth rises much faster than the others listed.")],
      "python"),
    L("Arrays, Searching and Sorting Basics",
      "Use linear and binary search and understand simple sorting algorithms.",
      """An array stores items in consecutive memory, so reading by index is O(1), but inserting or deleting in the middle is O(n) because items must shift.

Linear search checks items one by one and is O(n). Binary search needs a sorted array: compare with the middle item and discard half the remaining range each step, giving O(log n).

Bubble, selection and insertion sort are simple O(n^2) sorting algorithms useful for learning. Insertion sort is efficient for small or nearly sorted data.""",
      """def binary_search(sorted_items, target):
    low, high = 0, len(sorted_items) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_items[mid] == target:
            return mid
        if sorted_items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def insertion_sort(a):
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

print(binary_search([2, 5, 8, 12, 20], 12))   # 3
print(insertion_sort([5, 2, 9, 1]))""",
      "Contacts, product lists and dictionaries rely on binary search over sorted data to find an entry in a handful of steps.",
      "Count how many comparisons binary search needs to find a value in a sorted list of 1,000 numbers (hint: about log2 of 1000).",
      ["Index access is O(1); middle insertion is O(n).", "Binary search needs sorted data and is O(log n).", "Simple sorts are O(n^2).", "Insertion sort works well on nearly sorted data."],
      "binary search linear search bubble insertion sort explained",
      [Q("What must be true before using binary search?", "The data must be sorted", "The data must be unique", "The data must be numbers only", "The data must be in a linked list", "Binary search relies on order to discard half the range."),
       Q("What is the time complexity of binary search?", "O(log n)", "O(n)", "O(1)", "O(n log n)", "The search range halves each step."),
       Q("What is the worst-case time of bubble sort?", "O(n^2)", "O(n)", "O(log n)", "O(n log n)", "Nested passes over the array give quadratic time.")],
      "python"),
    L("Stacks and Queues",
      "Apply LIFO and FIFO structures to real problems.",
      """A stack is last-in, first-out (LIFO): the most recently added item leaves first. Its operations are push, pop and peek, all O(1). Stacks power undo features, browser back buttons, function call tracking and expression evaluation.

A queue is first-in, first-out (FIFO): the oldest item leaves first. Its operations are enqueue and dequeue. Queues model print jobs, customer service lines and breadth-first search. A deque (double-ended queue) allows adding and removing at both ends.

In Python a list works as a stack, and `collections.deque` should be used for queues because removing from the front of a list is O(n).""",
      """from collections import deque

def balanced(text):
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack

print(balanced("{[()]}"))   # True
print(balanced("(]"))       # False

queue = deque()
queue.append("job1")
queue.append("job2")
print(queue.popleft())      # job1""",
      "Text editors use a stack for undo/redo, and operating systems use queues to schedule tasks fairly.",
      "Use a stack to reverse a string, then use a queue to simulate three customers being served in arrival order.",
      ["Stack = LIFO; queue = FIFO.", "push/pop and enqueue/dequeue are O(1).", "Use deque for efficient queues in Python.", "Stacks match brackets and track function calls."],
      "stack and queue data structure explained lifo fifo",
      [Q("Which structure follows last-in, first-out order?", "Stack", "Queue", "Array only", "Set", "A stack removes the most recently added item first."),
       Q("Which real-world task is a natural queue?", "Print jobs waiting for a printer", "Undo in an editor", "Browser back button", "Function call tracking", "Print jobs are served in arrival order."),
       Q("Which operation adds an item to a stack?", "push", "dequeue", "peek", "pop", "push places an item on top of the stack.")],
      "python"),
    L("Linked Lists, Hash Tables and Trees",
      "Compare pointer-based structures and understand how hashing gives fast lookups.",
      """A linked list stores nodes that each hold data and a reference to the next node. Insertion or deletion at a known position is O(1) because no shifting is needed, but reaching the k-th item is O(n) because you must walk from the head.

A hash table converts a key into an array index with a hash function, giving average O(1) lookup, insertion and deletion. When two keys map to the same index, a collision occurs and is resolved by chaining or probing. Python's dict and set are hash tables.

A binary search tree keeps smaller values in the left subtree and larger ones in the right. When balanced, search, insert and delete are O(log n), and an in-order traversal visits values in sorted order.""",
      """class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root

def inorder(root):
    if root:
        yield from inorder(root.left)
        yield root.value
        yield from inorder(root.right)

root = None
for v in [8, 3, 10, 1, 6]:
    root = insert(root, v)
print(list(inorder(root)))   # [1, 3, 6, 8, 10]""",
      "Databases index data with tree structures, and caches and dictionaries use hash tables to find a record instantly.",
      "Build a linked list with add and remove methods, then count word frequencies using a dictionary.",
      ["Linked list: O(1) insert at a known node, O(n) access.", "Hash table: average O(1) lookup; collisions are possible.", "BST: smaller left, larger right.", "In-order traversal of a BST gives sorted output."],
      "linked list hash table binary search tree explained",
      [Q("What is the average lookup time in a good hash table?", "O(1)", "O(n)", "O(log n)", "O(n^2)", "Hashing jumps directly to the likely location."),
       Q("What does in-order traversal of a BST produce?", "Values in sorted order", "Values in reverse insertion order", "Only leaf nodes", "Random order", "Left, node, right visits ascending order."),
       Q("What is a hash collision?", "Two keys mapping to the same index", "A full table", "A deleted key", "An invalid key type", "Collisions are resolved by chaining or probing.")],
      "python"),
    L("Recursion, Graphs and Efficient Sorting",
      "Solve problems with recursion, merge sort and breadth-first search.",
      """Recursion solves a problem by solving smaller versions of itself. Every recursive function needs a base case that stops it, and a recursive step that moves toward that base case.

Divide-and-conquer algorithms split the problem, solve the parts and combine the results. Merge sort splits the list in half, sorts each half recursively and merges them, giving O(n log n) time in every case. Quick sort is usually O(n log n) on average but O(n^2) in the worst case.

A graph is a set of nodes (vertices) joined by edges and models networks, maps and relationships. Breadth-first search (BFS) explores neighbours level by level using a queue and finds the shortest path in an unweighted graph.""",
      """from collections import deque

def merge_sort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:]

def bfs(graph, start):
    seen, order, queue = {start}, [], deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph[node]:
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return order

print(merge_sort([6, 2, 9, 1, 5]))
print(bfs({"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}, "A"))""",
      "Maps use graph algorithms to find routes, social networks use BFS to suggest friends, and libraries use merge-style sorting for large datasets.",
      "Write a recursive function for the nth Fibonacci number, then rewrite it with memoisation and compare the speed.",
      ["Recursion needs a base case.", "Merge sort is O(n log n) in all cases.", "Graphs are nodes plus edges.", "BFS uses a queue and finds shortest unweighted paths."],
      "recursion merge sort graph bfs explained",
      [Q("What is the time complexity of merge sort?", "O(n log n)", "O(n^2)", "O(n)", "O(log n)", "It halves the list log n times and merges n items per level."),
       Q("Which structure does breadth-first search use?", "Queue", "Stack", "Heap only", "Hash set only", "BFS processes nodes in FIFO order."),
       Q("What is required in every recursive function?", "A base case", "A loop", "A global variable", "An array", "Without a base case the recursion never stops.")],
      "python"),
])

HTML_CSS = C("html-css", "HTML & CSS", "layout", "#e44d26",
    "Build and style real web pages: semantic HTML, forms, the box model, Flexbox, Grid and responsive design.", [
    L("HTML Structure and Semantic Elements",
      "Write well-structured pages with headings, links, images and semantic tags.",
      """HTML (HyperText Markup Language) describes the structure of a web page using elements written as tags. Every page has `<!DOCTYPE html>`, an `<html>` root, a `<head>` for metadata such as the title, and a `<body>` for visible content.

Use headings `<h1>` to `<h6>` for hierarchy, `<p>` for paragraphs, `<a href>` for links, `<img src alt>` for images and `<ul>`/`<ol>` with `<li>` for lists. Always write meaningful `alt` text for accessibility.

Semantic elements such as `<header>`, `<nav>`, `<main>`, `<section>`, `<article>` and `<footer>` describe the purpose of content, which helps search engines, screen readers and other developers.""",
      """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>My Portfolio</title>
</head>
<body>
  <header>
    <h1>Asha Kumar</h1>
    <nav><a href="#projects">Projects</a> | <a href="#contact">Contact</a></nav>
  </header>
  <main>
    <section id="projects">
      <h2>Projects</h2>
      <ul><li>Weather app</li><li>Quiz game</li></ul>
      <img src="photo.jpg" alt="Asha smiling at a laptop">
    </section>
  </main>
  <footer>&copy; 2026 Asha Kumar</footer>
</body>
</html>""",
      "Every website, from news sites to online shops, is built on HTML. Semantic markup helps Google understand the page and screen readers describe it.",
      "Build a one-page profile with a header, navigation, a projects section, an image with alt text and a footer.",
      ["<head> holds metadata; <body> holds visible content.", "Headings give a document outline.", "alt text makes images accessible.", "Semantic tags describe meaning, not appearance."],
      "html tutorial for beginners semantic elements structure",
      [Q("Which element holds the visible page content?", "<body>", "<head>", "<meta>", "<title>", "The body contains everything shown in the browser window."),
       Q("Why should every <img> have an alt attribute?", "It describes the image for accessibility and when it fails to load", "It sets the image size", "It makes the image load faster", "It adds a border", "Alt text serves screen readers and broken images."),
       Q("Which tag is the best choice for the main navigation links?", "<nav>", "<div>", "<span>", "<section>", "<nav> is the semantic element for navigation.")],
      "html"),
    L("Forms, Tables and Media",
      "Collect user input with forms and present data in tables.",
      """A `<form>` collects data. Its `action` says where to send it and `method` says how (`GET` puts data in the URL, `POST` sends it in the request body). Inputs are created with `<input type="text|email|password|number|checkbox|radio">`, and `<textarea>`, `<select>` and `<button>` add more controls.

Every control needs a `<label for="id">` linked to the input's `id` so that clicking the label focuses the field and screen readers can announce it. HTML5 validation attributes such as `required`, `minlength` and `pattern` check input before submission.

Tables use `<table>`, `<tr>`, `<th>` and `<td>` and should be used for tabular data, never for page layout. `<video>` and `<audio>` embed media with built-in controls.""",
      """<form action="/register" method="post">
  <label for="email">Email</label>
  <input type="email" id="email" name="email" required>

  <label for="course">Course</label>
  <select id="course" name="course">
    <option>Python</option>
    <option>React</option>
  </select>

  <label><input type="checkbox" name="newsletter"> Send me updates</label>
  <button type="submit">Join</button>
</form>

<table>
  <tr><th>Course</th><th>Lessons</th></tr>
  <tr><td>Python</td><td>5</td></tr>
</table>""",
      "Sign-up pages, search boxes, checkout forms and timetables are all built from forms and tables.",
      "Create a registration form with name, email, password and a country dropdown that uses built-in validation.",
      ["Link each <label> to its input with for/id.", "GET puts data in the URL; POST sends it in the body.", "required, minlength and pattern validate input.", "Use tables for data, not layout."],
      "html forms input types validation tables tutorial",
      [Q("Which method sends form data in the request body?", "POST", "GET", "PUT only", "HEAD", "POST keeps data out of the URL."),
       Q("Which attribute makes a field mandatory?", "required", "mandatory", "needed", "validate", "The required attribute blocks submission if the field is empty."),
       Q("Which tag defines a table header cell?", "<th>", "<td>", "<tr>", "<head>", "<th> marks a header cell.")],
      "html"),
    L("CSS Fundamentals and the Box Model",
      "Select elements, apply colours and typography and understand margin, border and padding.",
      """CSS (Cascading Style Sheets) controls how HTML looks. A rule has a selector and declarations: `h1 { color: navy; }`. Selectors target elements (`p`), classes (`.card`), IDs (`#hero`) and combinations like `nav a:hover`.

When rules conflict, specificity decides: ID selectors beat class selectors, which beat element selectors, and later rules win ties. This is the cascade.

Every element is a box made of content, padding, border and margin, working outward. With `box-sizing: border-box`, the width you set includes padding and border, which makes layouts far easier to predict. CSS variables like `--brand: #6366f1` and `var(--brand)` keep colours consistent.""",
      """:root {
  --brand: #6366f1;
}

* {
  box-sizing: border-box;
}

body {
  font-family: system-ui, sans-serif;
  margin: 0;
  color: #1f2937;
}

.card {
  width: 280px;
  padding: 20px;
  border: 1px solid #d1d5db;
  border-radius: 12px;
  margin: 16px;
}

.card:hover {
  border-color: var(--brand);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12);
}""",
      "Brand colours, spacing and typography across a whole website are controlled by a single stylesheet.",
      "Style a card component with padding, a border, rounded corners and a hover effect using a CSS variable for the accent colour.",
      ["A rule = selector + declarations.", "Specificity: ID > class > element.", "Box model: content, padding, border, margin.", "border-box includes padding and border in the width."],
      "css tutorial box model selectors specificity beginners",
      [Q("Which part of the box model is outermost?", "Margin", "Padding", "Border", "Content", "From inside out: content, padding, border, margin."),
       Q("Which selector has the highest specificity?", "#id", ".class", "element", "*", "ID selectors outrank classes and elements."),
       Q("What does box-sizing: border-box do?", "Includes padding and border in the element's width", "Removes the border", "Adds a margin", "Makes the box round", "Width then covers content, padding and border.")],
      "css"),
    L("Flexbox and CSS Grid Layout",
      "Create flexible one-dimensional and two-dimensional layouts.",
      """Flexbox lays out items in one direction. Set `display: flex` on the container, then use `flex-direction`, `justify-content` (main axis), `align-items` (cross axis), `gap` and `flex-wrap`. Children can grow or shrink with `flex: 1`.

CSS Grid handles rows and columns together. `display: grid` with `grid-template-columns: repeat(3, 1fr)` creates three equal columns, and `gap` spaces them. The `fr` unit means a fraction of the available space. `repeat(auto-fit, minmax(220px, 1fr))` makes a grid that adapts to the screen width without media queries.

A good rule: use Flexbox for components such as navigation bars and Grid for whole-page or card-grid layouts.""",
      """.navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  padding: 12px 24px;
}

.course-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 20px;
}

.course-grid .card {
  padding: 16px;
  border-radius: 12px;
  background: #f3f4f6;
}""",
      "Dashboards, shopping grids and navigation bars all use Flexbox and Grid for layouts that adapt to any screen.",
      "Build a navigation bar with Flexbox and a responsive grid of six cards that shows 1, 2 or 3 columns depending on width.",
      ["Flexbox is one-dimensional; Grid is two-dimensional.", "justify-content works on the main axis, align-items on the cross axis.", "fr means a fraction of free space.", "auto-fit with minmax makes responsive grids."],
      "css flexbox and grid tutorial layout responsive",
      [Q("Which property centres items along the cross axis in Flexbox?", "align-items", "justify-content", "flex-wrap", "gap", "align-items controls cross-axis alignment."),
       Q("What does 1fr mean in grid-template-columns?", "One fraction of the available space", "One pixel", "One font-relative unit", "One full row", "fr distributes free space proportionally."),
       Q("Which layout system suits a two-dimensional page layout best?", "CSS Grid", "Flexbox only", "Floats", "Tables", "Grid manages rows and columns together.")],
      "css"),
    L("Responsive Design, Transitions and Accessibility",
      "Make pages adapt to any screen, add polish with transitions and keep them usable for everyone.",
      """Responsive design means one page works on phones, tablets and desktops. Add `<meta name="viewport" content="width=device-width, initial-scale=1">`, use relative units such as `rem`, `%` and `vw`, and apply media queries like `@media (max-width: 600px) { ... }` to change layout on small screens. A mobile-first approach styles the small screen first and adds rules with `min-width`.

CSS transitions animate changes smoothly: `transition: transform 0.2s ease`. Animate `transform` and `opacity` for the best performance.

Accessibility means everyone can use the page: keep sufficient colour contrast, use semantic HTML, make controls reachable with the keyboard, keep a visible focus style and respect `prefers-reduced-motion`.""",
      """.card {
  padding: 1rem;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.card:hover,
.card:focus-visible {
  transform: translateY(-4px);
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.15);
}

.layout {
  display: grid;
  grid-template-columns: 240px 1fr;
}

@media (max-width: 700px) {
  .layout {
    grid-template-columns: 1fr;
  }
}

@media (prefers-reduced-motion: reduce) {
  .card { transition: none; }
}""",
      "Over half of web traffic is mobile, and accessible sites reach more users and often meet legal requirements.",
      "Make a two-column page that becomes one column below 700px and respects reduced-motion settings.",
      ["Use the viewport meta tag and relative units.", "Media queries change styles at breakpoints.", "Animate transform and opacity.", "Contrast, keyboard focus and semantic HTML support accessibility."],
      "responsive web design media queries css transitions accessibility",
      [Q("Which at-rule changes styles at specific screen sizes?", "@media", "@import", "@font-face", "@keyframes only", "Media queries apply styles conditionally."),
       Q("Which CSS properties are best to animate for performance?", "transform and opacity", "width and height", "margin and padding", "top and left", "These can be handled by the GPU without re-layout."),
       Q("What does prefers-reduced-motion let you do?", "Reduce animations for users who ask for it", "Speed up animations", "Disable images", "Change fonts", "It respects the user's system accessibility setting.")],
      "css"),
])

JAVASCRIPT = C("javascript", "JavaScript", "braces", "#f7b500",
    "Bring pages to life: core language features, the DOM, events, asynchronous code and modern ES6+ syntax.", [
    L("JavaScript Basics",
      "Declare variables with let and const, and use types, operators and functions.",
      """JavaScript runs in every browser and, through Node.js, on servers. Declare variables with `let` (can be reassigned) or `const` (cannot be reassigned); avoid the older `var`. The main types are number, string, boolean, null, undefined, object and symbol.

Use `===` for strict equality. The loose `==` converts types first (`"5" == 5` is true) and causes surprises. Values such as `0`, `""`, `null`, `undefined`, `NaN` and `false` are falsy.

Functions can be declared normally or as arrow functions: `const add = (a, b) => a + b;`. Template literals with backticks insert values: `Hello ${name}`.""",
      """const name = "Asha";
let score = 80;
score += 5;

const add = (a, b) => a + b;

console.log(`Hello ${name}, score ${score}`);
console.log(add(2, 3));
console.log(5 === "5", 5 == "5");   // false true
console.log(typeof score, typeof name);""",
      "All interactive web features, from form validation to live search, start with variables, operators and functions.",
      "Write an arrow function that converts Celsius to Fahrenheit and prints a table for 0 to 100 in steps of 10.",
      ["Prefer const, use let when reassigning.", "Use === instead of ==.", "Arrow functions give concise syntax.", "Template literals use backticks and ${}."],
      "javascript basics variables let const functions tutorial",
      [Q("Which keyword declares a variable that cannot be reassigned?", "const", "let", "var", "static", "const prevents reassignment of the binding."),
       Q("What is the result of 5 === '5'?", "false", "true", "undefined", "An error", "Strict equality also compares types."),
       Q("Which syntax correctly inserts a variable into a string?", "`Hi ${name}`", "'Hi ${name}'", "\"Hi {name}\"", "Hi + $name", "Template literals use backticks with ${}.")],
      "javascript"),
    L("Arrays, Objects and Array Methods",
      "Transform data with map, filter and reduce.",
      """Arrays are ordered lists and objects are collections of key-value pairs. Objects are written `{ name: "Ravi", age: 20 }` and read with dot notation (`user.name`) or brackets (`user["name"]`).

Modern JavaScript prefers array methods over manual loops. `map` transforms every item into a new array, `filter` keeps items that pass a test, `find` returns the first match and `reduce` combines all items into one value. None of them modify the original array.

Destructuring (`const { name, age } = user;`) and the spread operator (`[...a, ...b]`, `{ ...user, age: 21 }`) copy and unpack data concisely.""",
      """const students = [
  { name: "Asha", marks: 92 },
  { name: "Ravi", marks: 58 },
  { name: "Meena", marks: 77 },
];

const names = students.map(s => s.name);
const passed = students.filter(s => s.marks >= 60);
const average = students.reduce((sum, s) => sum + s.marks, 0) / students.length;

const { name } = students[0];
const updated = { ...students[1], marks: 65 };

console.log(names, passed.length, average.toFixed(1), name, updated);""",
      "Every app that shows lists, such as products, messages or posts, transforms arrays of objects fetched from a server.",
      "Given an array of products with price and category, calculate the total price of one category using filter and reduce.",
      ["map transforms, filter selects, reduce combines.", "These methods return new values and do not mutate.", "Destructuring unpacks values.", "Spread copies arrays and objects."],
      "javascript array methods map filter reduce destructuring spread",
      [Q("Which method creates a new array by transforming every item?", "map", "filter", "forEach", "find", "map returns a new array of transformed items."),
       Q("What does [...a, ...b] do?", "Combines two arrays into a new one", "Deletes both arrays", "Compares two arrays", "Sorts both arrays", "The spread operator expands the items of each array."),
       Q("What does filter return?", "A new array with items that pass the test", "The first matching item", "A single number", "The original array modified", "filter keeps items for which the callback returns true.")],
      "javascript"),
    L("The DOM and Events",
      "Select elements, change the page and respond to user actions.",
      """The Document Object Model (DOM) is the browser's tree representation of the page, which JavaScript can read and change. Select elements with `document.querySelector("#id")` or `querySelectorAll(".class")`, and change them with `textContent`, `classList.add()` or `style`.

Events let code react to the user. `element.addEventListener("click", handler)` runs `handler` when the click happens, and the handler receives an event object (`event.target`, `event.preventDefault()`).

Prefer `textContent` over `innerHTML` when inserting user-provided text, because `innerHTML` can execute malicious HTML and cause cross-site scripting (XSS) vulnerabilities.""",
      """<button id="like">Like</button>
<p id="count">0 likes</p>

<script>
  let likes = 0;
  const button = document.querySelector("#like");
  const output = document.querySelector("#count");

  button.addEventListener("click", () => {
    likes += 1;
    output.textContent = `${likes} likes`;
    button.classList.toggle("active");
  });
</script>""",
      "Dropdown menus, like buttons, form checks and live counters all work by listening for events and updating the DOM.",
      "Build a to-do list where pressing Enter in an input adds an item and clicking an item removes it.",
      ["The DOM is a tree of page elements.", "querySelector selects elements.", "addEventListener attaches event handlers.", "Use textContent for untrusted text to avoid XSS."],
      "javascript dom manipulation events addeventlistener tutorial",
      [Q("Which method attaches a click handler?", "addEventListener", "attachClick", "onclickAdd", "listen", "addEventListener registers a function for an event type."),
       Q("Which property is safest for inserting plain user text?", "textContent", "innerHTML", "outerHTML", "document.write", "textContent does not parse the text as HTML."),
       Q("What does the DOM represent?", "The page as a tree of objects", "The server database", "A CSS file", "The browser history only", "It lets scripts read and modify the document.")],
      "javascript"),
    L("Asynchronous JavaScript: Promises, async/await and fetch",
      "Load data without freezing the page.",
      """JavaScript runs one task at a time on a single thread, so slow operations such as network requests must be asynchronous. The event loop runs other code while waiting and resumes when the result arrives.

A Promise represents a value that will arrive later. It is pending, then either fulfilled or rejected. `async` functions return Promises and `await` pauses inside them until a Promise settles, letting asynchronous code read like synchronous code. Wrap awaited calls in `try/catch` to handle errors.

`fetch(url)` makes HTTP requests and returns a Promise of a Response. Check `response.ok` and call `response.json()` to read JSON.""",
      """async function loadUser(id) {
  try {
    const response = await fetch(`https://jsonplaceholder.typicode.com/users/${id}`);
    if (!response.ok) {
      throw new Error(`Request failed: ${response.status}`);
    }
    const user = await response.json();
    console.log(user.name);
  } catch (error) {
    console.error("Could not load user:", error.message);
  }
}

loadUser(1);
console.log("This prints first, because fetch is asynchronous");""",
      "Weather widgets, chat apps and dashboards fetch fresh data from APIs without reloading the page.",
      "Fetch a list of posts from a public API and render the first ten titles in a list, showing a loading message and an error message.",
      ["Async code keeps the page responsive.", "A Promise is pending, fulfilled or rejected.", "await pauses an async function until the Promise settles.", "Check response.ok and use try/catch."],
      "javascript promises async await fetch api tutorial",
      [Q("What does await do inside an async function?", "Waits for a Promise to settle", "Blocks the entire browser", "Creates a new thread", "Cancels the Promise", "Only that function pauses; other code keeps running."),
       Q("What does fetch() return?", "A Promise of a Response", "The JSON data directly", "A string", "An array", "You then call response.json() to read the body."),
       Q("Which block handles errors from awaited calls?", "try/catch", "if/else", "switch", "finally only", "Rejected Promises throw inside async functions and are caught with catch.")],
      "javascript"),
    L("Modules, Classes and Modern JavaScript",
      "Organise code with ES modules and classes, and use modern features such as optional chaining.",
      """ES modules split code into files. `export` makes a function or value available and `import { name } from "./file.js"` uses it. Modules keep code organised, avoid global variables and are standard in modern projects built with tools such as Vite.

JavaScript classes provide a clear syntax for objects: a `constructor`, methods, `extends` for inheritance and `#private` fields. Under the hood they still use prototypes.

Useful modern features include optional chaining (`user?.address?.city` returns undefined instead of crashing), nullish coalescing (`value ?? "default"` replaces only null or undefined), and `localStorage` for saving small amounts of data in the browser.""",
      """// utils.js
export function formatPrice(value) {
  return `Rs. ${value.toFixed(2)}`;
}

// main.js
import { formatPrice } from "./utils.js";

class Cart {
  #items = [];

  add(name, price) {
    this.#items.push({ name, price });
  }

  total() {
    return this.#items.reduce((sum, item) => sum + item.price, 0);
  }
}

const cart = new Cart();
cart.add("Notebook", 120);
cart.add("Pen", 20);
console.log(formatPrice(cart.total()));

const user = { profile: null };
console.log(user.profile?.city ?? "City not set");""",
      "Large front-end projects are split into hundreds of small modules and classes so teams can work on them independently.",
      "Create a module that exports a TodoList class that saves its items to localStorage and reloads them on startup.",
      ["export/import share code between files.", "Classes use constructor, extends and #private fields.", "?. avoids errors on missing properties.", "?? replaces only null or undefined."],
      "javascript es6 modules classes optional chaining nullish coalescing",
      [Q("Which keyword makes a function available to other modules?", "export", "public", "module", "share", "export exposes a binding for import elsewhere."),
       Q("What does user?.address?.city return if address is undefined?", "undefined", "An error", "null", "An empty string", "Optional chaining short-circuits to undefined."),
       Q("What does value ?? 'default' return when value is 0?", "0", "'default'", "undefined", "null", "?? only replaces null and undefined, and 0 is neither.")],
      "javascript"),
])

REACT = C("react", "React", "atom", "#0ea5e9",
    "Build modern interfaces with components, JSX, props, state, hooks and data fetching.", [
    L("Components and JSX",
      "Describe the UI as reusable components written in JSX.",
      """React builds user interfaces from small, reusable pieces called components. A component is a JavaScript function whose name starts with a capital letter and that returns JSX, a syntax that looks like HTML but is written inside JavaScript.

JSX rules: return one root element (or a fragment `<>...</>`), close every tag, use `className` instead of `class`, and put JavaScript expressions inside curly braces `{}`. Components are used like tags: `<Welcome />`.

React updates the real page efficiently by comparing a lightweight copy of the UI (the virtual DOM) and applying only the differences. Tools such as Vite create a React project in seconds: `npm create vite@latest`.""",
      """function Welcome() {
  const name = "Asha";
  const year = new Date().getFullYear();

  return (
    <section className="welcome">
      <h1>Hello, {name}!</h1>
      <p>It is {year}. Keep learning.</p>
    </section>
  );
}

export default function App() {
  return (
    <>
      <Welcome />
      <Welcome />
    </>
  );
}""",
      "Facebook, Instagram and thousands of web apps are assembled from components such as buttons, cards and menus that are reused across pages.",
      "Create a Header, a Footer and a ProfileCard component and combine them inside App.",
      ["Component names start with a capital letter.", "JSX needs one root element or a fragment.", "Use className, not class.", "Curly braces embed JavaScript expressions."],
      "react js tutorial for beginners components jsx vite",
      [Q("What must a React component name start with?", "A capital letter", "A lowercase letter", "An underscore", "A number", "Capitalisation distinguishes components from HTML tags."),
       Q("How do you embed a JavaScript expression in JSX?", "With curly braces {}", "With double parentheses", "With backticks only", "With <% %>", "Anything inside {} is evaluated as JavaScript."),
       Q("Which attribute applies a CSS class in JSX?", "className", "class", "cssClass", "styleClass", "class is a reserved word in JavaScript, so JSX uses className.")],
      "jsx"),
    L("Props and Rendering Lists",
      "Pass data into components and render arrays with keys.",
      """Props (properties) are inputs passed from a parent to a child component, written like HTML attributes: `<Card title="Python" lessons={5} />`. The child receives them as an object and usually destructures them: `function Card({ title, lessons })`. Props are read-only; a component must never modify its own props.

To render a list, use `array.map()` to turn data into JSX. Each item needs a stable, unique `key` prop (such as an id) so React can track items when the list changes. Avoid using the array index as the key if the list can be reordered.

Conditional rendering uses `condition && <Element />` or a ternary `condition ? <A /> : <B />`.""",
      """function CourseCard({ title, lessons, done }) {
  return (
    <li>
      <strong>{title}</strong> - {lessons} lessons
      {done && <span> (completed)</span>}
    </li>
  );
}

export default function CourseList() {
  const courses = [
    { id: 1, title: "Python", lessons: 5, done: true },
    { id: 2, title: "React", lessons: 5, done: false },
  ];

  return (
    <ul>
      {courses.map(course => (
        <CourseCard key={course.id} {...course} />
      ))}
    </ul>
  );
}""",
      "Product grids, message lists and feeds are rendered from arrays of data, with props customising each card.",
      "Create a ProductCard component that receives name, price and inStock props and render a list of five products.",
      ["Props flow from parent to child and are read-only.", "map() renders lists.", "Each list item needs a unique stable key.", "Use && or a ternary for conditional UI."],
      "react props lists keys conditional rendering tutorial",
      [Q("Can a component modify the props it receives?", "No, props are read-only", "Yes, freely", "Only strings", "Only in class components", "Data flows down and props must be treated as immutable."),
       Q("Why does each list item need a key?", "So React can identify items when the list changes", "To style the item", "To sort the list", "To make it clickable", "Keys help React update lists efficiently and correctly."),
       Q("Which expression renders a message only when loggedIn is true?", "{loggedIn && <p>Welcome</p>}", "{if loggedIn <p>Welcome</p>}", "{loggedIn ? }", "<if loggedIn>", "JSX uses expressions such as && and ternaries, not if statements.")],
      "jsx"),
    L("State and Events with useState",
      "Make components interactive by remembering values between renders.",
      """State is data that a component remembers and that changes over time. The `useState` hook returns the current value and a setter: `const [count, setCount] = useState(0);`. Calling the setter schedules a re-render with the new value.

Never change state directly (`count++`). Always use the setter, and when the new state depends on the old, pass a function: `setCount(c => c + 1)`. For objects and arrays create a new copy, for example `setItems([...items, newItem])`.

Events use camelCase handlers such as `onClick` and `onChange`. For form inputs, a controlled input stores its value in state and updates it on every change.""",
      """import { useState } from "react";

export default function Counter() {
  const [count, setCount] = useState(0);
  const [text, setText] = useState("");

  return (
    <div>
      <p>Clicked {count} times</p>
      <button onClick={() => setCount(c => c + 1)}>Add</button>

      <input
        value={text}
        onChange={event => setText(event.target.value)}
        placeholder="Type here"
      />
      <p>You typed: {text}</p>
    </div>
  );
}""",
      "Shopping carts, like buttons, toggles and form fields are all state that changes as the user interacts.",
      "Build a to-do app: an input adds tasks to an array in state and a button next to each task removes it.",
      ["useState returns [value, setter].", "Never mutate state directly.", "Use the functional form when new state depends on old.", "Controlled inputs keep their value in state."],
      "react usestate hook tutorial events controlled inputs",
      [Q("What does useState return?", "The current value and a setter function", "Only the current value", "A Promise", "A DOM element", "Array destructuring gives you [state, setState]."),
       Q("Which is the correct way to add an item to array state?", "setItems([...items, newItem])", "items.push(newItem)", "items = [...items, newItem]", "setItems.push(newItem)", "State must be replaced with a new array, not mutated."),
       Q("What happens after calling a state setter?", "The component re-renders with the new value", "The page reloads", "The server is notified", "Nothing until refresh", "State changes trigger a re-render.")],
      "jsx"),
    L("Effects, Data Fetching and useRef",
      "Run code after rendering with useEffect and load data from an API.",
      """`useEffect` runs code after React renders, which is the place for side effects such as fetching data, subscribing to events or setting timers. Its second argument is the dependency array: an empty array `[]` runs the effect once after the first render, and `[id]` re-runs it whenever `id` changes.

An effect can return a cleanup function that runs before the next effect and when the component unmounts, for example clearing an interval or aborting a request.

Typical data loading keeps three pieces of state: `data`, `loading` and `error`. `useRef` stores a mutable value or DOM element that does not trigger a re-render when it changes.""",
      """import { useEffect, useState } from "react";

export default function Users() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const controller = new AbortController();
    fetch("https://jsonplaceholder.typicode.com/users", { signal: controller.signal })
      .then(res => {
        if (!res.ok) throw new Error("Request failed");
        return res.json();
      })
      .then(setUsers)
      .catch(err => {
        if (err.name !== "AbortError") setError(err.message);
      })
      .finally(() => setLoading(false));
    return () => controller.abort();
  }, []);

  if (loading) return <p>Loading...</p>;
  if (error) return <p>{error}</p>;
  return <ul>{users.map(u => <li key={u.id}>{u.name}</li>)}</ul>;
}""",
      "Dashboards and feeds load their data from APIs when they appear and show loading and error states while waiting.",
      "Fetch posts from a public API, show a loading message and an error message, and add a search box that filters the loaded posts.",
      ["useEffect runs side effects after render.", "[] means run once; [x] re-runs when x changes.", "Return a cleanup function to stop timers or requests.", "Track data, loading and error states."],
      "react useeffect hook fetch data api loading error tutorial",
      [Q("What does an empty dependency array [] mean in useEffect?", "The effect runs once after the first render", "The effect never runs", "The effect runs on every render", "The effect runs before rendering", "No dependencies means nothing triggers a re-run."),
       Q("What is the purpose of the function returned from useEffect?", "Cleanup when the component unmounts or before re-running", "Return the data to render", "Start the effect again", "Handle errors only", "It cleans up timers, subscriptions or requests."),
       Q("Which hook stores a value that does not cause re-render when changed?", "useRef", "useState", "useEffect", "useMemo", "Updating ref.current does not trigger a render.")],
      "jsx"),
    L("Routing, Context and Building Production Apps",
      "Share data without prop drilling, split the app into pages and prepare for deployment.",
      """Passing props through many layers (prop drilling) becomes tiring. `createContext` and `useContext` let any component read shared data such as the logged-in user or theme without passing it manually.

Single-page applications show different pages without reloading the browser. A router such as React Router maps URLs to components, supports links and nested routes and keeps the back button working.

Good practice: keep components small, lift state up to the nearest common parent, handle loading and error states, never store secrets in front-end code, and run `npm run build` to create the optimised production bundle that you deploy to any static host.""",
      """import { createContext, useContext, useState } from "react";

const ThemeContext = createContext("light");

function ThemeProvider({ children }) {
  const [theme, setTheme] = useState("light");
  const toggle = () => setTheme(t => (t === "light" ? "dark" : "light"));
  return (
    <ThemeContext.Provider value={{ theme, toggle }}>
      {children}
    </ThemeContext.Provider>
  );
}

function ThemeButton() {
  const { theme, toggle } = useContext(ThemeContext);
  return <button onClick={toggle}>Theme: {theme}</button>;
}

export default function App() {
  return (
    <ThemeProvider>
      <ThemeButton />
    </ThemeProvider>
  );
}""",
      "Large apps use context for the logged-in user, a router for pages and a production build so that they load quickly for every visitor.",
      "Add a dark-mode toggle using context, then split a small app into three routed pages.",
      ["Context shares data without prop drilling.", "Routers map URLs to components in single-page apps.", "Lift state up to a common parent.", "npm run build creates the production bundle."],
      "react context api react router production build tutorial",
      [Q("What problem does Context solve?", "Passing data through many component levels (prop drilling)", "Slow network requests", "CSS conflicts", "Server errors", "Any component can read the shared value directly."),
       Q("What does npm run build do in a Vite project?", "Creates an optimised production bundle", "Starts the dev server", "Installs packages", "Runs the tests", "The build output is what you deploy."),
       Q("What is a single-page application?", "An app that changes views without reloading the whole page", "A website with one HTML file and no JavaScript", "An app limited to one user", "A page without images", "A client-side router swaps views in the same page.")],
      "jsx"),
])

COURSES = [DSA, HTML_CSS, JAVASCRIPT, REACT]
