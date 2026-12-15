from .helpers import C, L, Q

PYTHON = C("python", "Python Programming", "code", "#3776ab",
    "Learn the world's most beginner-friendly language: variables, control flow, functions, collections and classes.", [
    L("Variables, Data Types and Input",
      "Store values, understand Python's core types and read input from the user.",
      """A variable is a name that refers to a value stored in memory. In Python you create one simply by assigning with `=`; there is no type keyword because Python is dynamically typed, so the type belongs to the value, not the name.

The core built-in types are `int` (whole numbers), `float` (decimals), `str` (text), `bool` (True or False) and `NoneType` (the single value None). Use `type(x)` to inspect a value and `int()`, `float()` or `str()` to convert between types.

The `input()` function pauses the program and always returns a string, so numeric input must be converted before doing arithmetic.""",
      """name = input("Your name: ")
age = int(input("Your age: "))
height = 1.72
is_student = True

print(f"Hello {name}!")
print("Next year you will be", age + 1)
print(type(height), type(is_student))""",
      "Every app that reads a form, a file or a sensor value starts by storing data in typed variables, for example a shopping cart total or a user's age.",
      "Write a program that asks for the price and quantity of an item, converts them to numbers and prints the total cost with two decimal places.",
      ["Assignment with = creates a variable; no type declaration is needed.", "Core types: int, float, str, bool, NoneType.", "input() always returns a string; convert it with int() or float().", "f-strings like f\"Hi {name}\" format text cleanly."],
      "python variables data types input tutorial for beginners",
      [Q("Which line correctly creates a variable that holds the text Hello?", 's = "Hello"', 'string s = "Hello"', "s := Hello", "var s -> Hello", "Python needs no type keyword; assignment with = is enough."),
       Q("What type does input() always return?", "str", "int", "float", "bool", "input() returns text, so convert it with int() or float() when you need a number."),
       Q("What is the value of type(3.5)?", "<class 'float'>", "<class 'int'>", "<class 'decimal'>", "<class 'number'>", "Numbers written with a decimal point are floats.")],
      "python"),
    L("Conditions and Loops",
      "Make decisions with if/elif/else and repeat work with for and while loops.",
      """Conditional statements choose which block runs. `if` tests a condition, `elif` tests another one if the first failed, and `else` runs when nothing matched. Python uses indentation, not braces, to mark blocks, so consistent spacing is part of the syntax.

A `for` loop repeats once per item of a sequence, often produced by `range(start, stop)`, where stop is excluded. A `while` loop repeats as long as its condition stays true, so something inside it must eventually change the condition.

`break` leaves a loop immediately and `continue` skips to the next iteration.""",
      """marks = [82, 45, 67, 91]
for m in marks:
    if m >= 90:
        grade = "A"
    elif m >= 60:
        grade = "B"
    else:
        grade = "Fail"
    print(m, grade)

count = 3
while count > 0:
    print("Countdown", count)
    count -= 1""",
      "Login systems use conditions to allow or deny access, and batch jobs use loops to process thousands of records automatically.",
      "Print the multiplication table of any number up to 10 using a for loop, then skip the multiples of 5 using continue.",
      ["Blocks are defined by indentation.", "elif chains several conditions; else is the fallback.", "range(1, 5) produces 1, 2, 3, 4 (stop is excluded).", "break exits a loop; continue skips to the next iteration."],
      "python if else for while loops tutorial",
      [Q("What does range(1, 5) produce?", "1, 2, 3, 4", "1, 2, 3, 4, 5", "0, 1, 2, 3, 4", "2, 3, 4, 5", "range stops before the stop value, so 5 is not included."),
       Q("Which keyword skips the rest of the current loop iteration?", "continue", "break", "pass", "exit", "continue jumps to the next iteration; break ends the loop entirely."),
       Q("How does Python mark the body of an if statement?", "Indentation", "Curly braces", "begin/end keywords", "Semicolons", "Python uses consistent indentation to define blocks.")],
      "python"),
    L("Functions",
      "Package reusable logic with parameters, return values and default arguments.",
      """A function is a named block of code defined with `def`. It can accept parameters, and it sends a result back to the caller with `return`. A function with no return statement returns `None`.

Parameters can have default values, which are used when the caller omits that argument. Arguments can be passed by position or by keyword (`greet(name="Asha")`), which makes calls easier to read.

Variables created inside a function are local to it. Small, single-purpose functions are easier to test and reuse than long scripts.""",
      """def area(width, height=1):
    return width * height

def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(area(4, 5))        # 20
print(area(7))           # 7
print(greet("Asha"))
print(greet(greeting="Vanakkam", name="Ravi"))""",
      "Libraries are collections of functions. A payment system, for instance, reuses one calculate_tax() function everywhere instead of copying the formula.",
      "Write a function is_prime(n) that returns True or False, then use it to print all primes below 50.",
      ["def defines a function; return sends back a result.", "Default parameters make arguments optional.", "Keyword arguments improve readability.", "Variables defined inside a function are local."],
      "python functions tutorial parameters return default arguments",
      [Q("What does a Python function return if it has no return statement?", "None", "0", "An empty string", "It raises an error", "Without return, a function returns None."),
       Q("Which keyword defines a function?", "def", "func", "function", "lambda only", "def introduces a named function."),
       Q("Given def f(a, b=2): return a * b, what is f(5)?", "10", "5", "7", "An error", "b defaults to 2, so 5 * 2 = 10.")],
      "python"),
    L("Lists, Tuples, Dictionaries and Sets",
      "Choose the right collection to store and organise groups of data.",
      """A `list` is an ordered, changeable sequence written with square brackets. A `tuple` is ordered but immutable. A `dict` stores key-value pairs and looks values up by key in constant average time. A `set` stores unique items with no duplicates and no order.

Indexing starts at 0, negative indexes count from the end, and slicing `items[1:3]` returns a new list. List comprehensions such as `[x*x for x in nums]` build lists in one readable line.

Pick the collection by how the data will be used: ordered items use a list, fixed records a tuple, lookups by name a dict and uniqueness a set.""",
      """nums = [3, 1, 4, 1, 5]
nums.append(9)
print(nums[0], nums[-1], nums[1:3])
print([n * n for n in nums if n % 2 == 1])

student = {"name": "Meena", "marks": 88}
student["city"] = "Coimbatore"
for key, value in student.items():
    print(key, "->", value)

print(set(nums))   # duplicates removed""",
      "A contacts app stores each person as a dictionary and keeps all of them in a list; a set quickly finds unique email addresses.",
      "Given a sentence, count how many times each word appears using a dictionary and print the result.",
      ["Lists are ordered and mutable; tuples are ordered and immutable.", "Dictionaries map unique keys to values.", "Sets remove duplicates automatically.", "Slicing and comprehensions make list work concise."],
      "python list tuple dictionary set tutorial",
      [Q("Which collection does NOT allow duplicate values?", "set", "list", "tuple", "dict values", "A set keeps only unique elements."),
       Q("What is nums[-1] for nums = [3, 1, 4]?", "4", "3", "1", "An error", "Negative indexes count from the end; -1 is the last item."),
       Q("Which of these is immutable?", "tuple", "list", "dict", "set", "Tuples cannot be changed after creation.")],
      "python"),
    L("Classes, Error Handling and Files",
      "Model real things with classes, handle failures with try/except and save data to files.",
      """A class is a blueprint and an object is an instance built from it. The `__init__` method runs when an object is created and sets its attributes, and `self` refers to the current object. Methods are functions defined inside the class.

Inheritance lets a class reuse another's behaviour: `class Dog(Animal)`. A subclass can override methods to change behaviour.

Errors are handled with `try`/`except`. Code that might fail goes in `try`; the matching `except` block runs if that error occurs, and `finally` always runs. Catch specific exceptions rather than hiding every error.

Files are opened with `open(path, mode)`; `with open(...) as f:` closes the file automatically even if an error occurs. Modes are `r` (read), `w` (write, replacing the file) and `a` (append). The `json` module saves dictionaries and lists as text and loads them back.""",
      """class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

import json

acc = Account("Kavin", 500)
try:
    acc.withdraw(800)
except ValueError as error:
    print("Error:", error)
finally:
    print("Balance:", acc.balance)

with open("account.json", "w") as f:
    json.dump({"owner": acc.owner, "balance": acc.balance}, f)""",
      "Banking, games and web frameworks model users, accounts and items as objects, wrap risky operations such as file or network access in try/except and save settings as JSON files.",
      "Create a Student class with name and marks, add a method that returns a grade, handle the case where marks are not a number and save the students to a JSON file.",
      ["__init__ initialises each new object.", "Inheritance reuses and extends behaviour.", "try/except/finally handles errors gracefully.", "with open(...) closes files automatically; json saves structured data."],
      "python classes exception handling file handling json tutorial",
      [Q("What is the purpose of __init__ in a class?", "It initialises a new object's attributes", "It deletes an object", "It imports modules", "It defines a loop", "__init__ is the constructor-style method called on object creation."),
       Q("Which block always runs, whether or not an exception occurred?", "finally", "except", "else only", "catch", "finally is used for clean-up that must always happen."),
       Q("Why use 'with open(...) as f'?", "The file is closed automatically, even after an error", "It makes the file read-only", "It encrypts the file", "It runs faster than any other method", "The with statement guarantees clean-up.")],
      "python"),
])

JAVA = C("java", "Java Programming", "coffee", "#e76f00",
    "Build a strong object-oriented foundation with Java: syntax, control flow, classes, inheritance and collections.", [
    L("Java Basics and the JVM",
      "Understand how Java runs, and write your first program with variables and types.",
      """Java source files (.java) are compiled by `javac` into bytecode (.class files), which the Java Virtual Machine (JVM) runs. This is why Java is described as "write once, run anywhere": the same bytecode runs on any system with a JVM.

Java is statically typed, so every variable has a declared type such as `int`, `double`, `boolean`, `char` or `String`. Every program starts at `public static void main(String[] args)` inside a class.

Statements end with a semicolon and blocks use curly braces.""",
      """public class Hello {
    public static void main(String[] args) {
        String name = "NEXVORA";
        int year = 2026;
        double rate = 4.5;
        boolean active = true;

        System.out.println("Welcome to " + name);
        System.out.println("Year: " + year + ", rate: " + rate);
    }
}""",
      "Java powers Android apps, banking back-ends and large enterprise systems because its bytecode is portable and its type system catches mistakes early.",
      "Write a program that stores your name, age and height in suitably typed variables and prints a one-line summary.",
      ["javac compiles to bytecode; the JVM runs it.", "Java is statically typed.", "Execution starts at main().", "Statements end with ;"],
      "java basics jvm jdk jre first program tutorial",
      [Q("What does the javac command produce?", "Bytecode (.class files)", "Machine code for one CPU", "A JAR installer", "Source code", "javac compiles .java source into bytecode that the JVM runs."),
       Q("Which method is the entry point of a Java program?", "public static void main(String[] args)", "start()", "run()", "init()", "The JVM looks for this exact main signature."),
       Q("Which type stores true or false?", "boolean", "bit", "bool", "Boolean8", "boolean is the primitive logical type in Java.")],
      "java"),
    L("Control Flow and Methods",
      "Use if, switch and loops, and organise code into methods.",
      """Java provides `if`/`else`, `switch`, and three loops: `for`, `while` and `do-while`. The do-while loop always runs its body at least once because the condition is checked afterwards.

A method has a return type, a name and parameters, for example `static int square(int n)`. A method that returns nothing uses `void`. Methods with the same name but different parameters are overloaded.

Arrays hold a fixed number of values of one type, declared like `int[] marks = new int[5];`, and are indexed from 0.""",
      """public class Demo {
    static int square(int n) {
        return n * n;
    }

    public static void main(String[] args) {
        int[] marks = {70, 85, 92};
        int total = 0;
        for (int m : marks) {
            total += m;
        }
        System.out.println("Average: " + total / marks.length);

        switch (marks.length) {
            case 3: System.out.println("Three subjects"); break;
            default: System.out.println("Other");
        }
        System.out.println(square(6));
    }
}""",
      "Billing software loops over line items and calls methods such as calculateGST() to avoid repeating logic.",
      "Write a method isEven(int n) and use a loop to print all even numbers from 1 to 20.",
      ["for, while and do-while are Java's loops.", "Methods declare a return type; void means nothing is returned.", "Overloading reuses a name with different parameters.", "Arrays are fixed-size and zero-indexed."],
      "java loops methods arrays tutorial for beginners",
      [Q("Which loop is guaranteed to run at least once?", "do-while", "for", "while", "for-each", "do-while checks its condition after the body."),
       Q("What does the return type void mean?", "The method returns nothing", "The method returns null", "The method is private", "The method is static", "void methods do not return a value."),
       Q("What is the index of the first element in a Java array?", "0", "1", "-1", "It depends on the type", "Java arrays are zero-indexed.")],
      "java"),
    L("Classes, Objects and Encapsulation",
      "Create classes with fields, constructors and private data exposed through getters and setters.",
      """A class defines the fields (data) and methods (behaviour) of a kind of object. You create an object with `new`, which calls the class's constructor. The keyword `this` refers to the current object.

Encapsulation means hiding internal data by making fields `private` and exposing controlled access through public getter and setter methods. This lets a class validate values, for example refusing a negative balance.

Static members belong to the class itself, not to any single object.""",
      """class Student {
    private String name;
    private int marks;

    Student(String name, int marks) {
        this.name = name;
        setMarks(marks);
    }

    public int getMarks() { return marks; }

    public void setMarks(int marks) {
        if (marks < 0 || marks > 100) {
            throw new IllegalArgumentException("Marks must be 0-100");
        }
        this.marks = marks;
    }

    public String getName() { return name; }
}""",
      "Every Android screen, bank account or product record in a Java system is an object whose data is protected by encapsulation.",
      "Design a BankAccount class with private balance, deposit and withdraw methods that reject invalid amounts.",
      ["new creates an object by calling a constructor.", "private fields + public methods = encapsulation.", "this refers to the current object.", "static members belong to the class."],
      "java classes objects constructors encapsulation tutorial",
      [Q("Which keyword creates a new object?", "new", "create", "make", "alloc", "new allocates the object and calls its constructor."),
       Q("What is the main benefit of making fields private?", "Controlled, validated access to data", "Faster execution", "Smaller class files", "Automatic inheritance", "Encapsulation protects the object's internal state."),
       Q("What does 'this' refer to inside a method?", "The current object", "The parent class", "The main method", "The last created object", "this is a reference to the object whose method is running.")],
      "java"),
    L("Inheritance, Polymorphism and Interfaces",
      "Reuse code with extends, override methods and program to interfaces.",
      """Inheritance lets a subclass reuse a superclass with `extends`. The subclass can override a method to supply its own version, and `super` calls the parent's version. Java allows a class to extend only one class.

Polymorphism means a parent-type variable can refer to any subclass object, and the overridden method that runs is decided at runtime. An `interface` is a contract listing methods a class promises to implement, and a class can implement many interfaces.

Abstract classes mix shared code with methods that subclasses must supply.""",
      """interface Shape {
    double area();
}

class Circle implements Shape {
    private double r;
    Circle(double r) { this.r = r; }
    public double area() { return Math.PI * r * r; }
}

class Rectangle implements Shape {
    private double w, h;
    Rectangle(double w, double h) { this.w = w; this.h = h; }
    public double area() { return w * h; }
}

public class Main {
    public static void main(String[] args) {
        Shape[] shapes = { new Circle(2), new Rectangle(3, 4) };
        for (Shape s : shapes) {
            System.out.println(s.area());
        }
    }
}""",
      "Payment gateways define a PaymentMethod interface so card, UPI and wallet classes can be swapped without changing the checkout code.",
      "Create an Animal base class with a speak() method, override it in Dog and Cat, and call it through an Animal array.",
      ["extends gives single inheritance.", "Overriding replaces parent behaviour; super reaches the parent.", "A parent-type reference can hold a subclass object (polymorphism).", "A class can implement many interfaces."],
      "java inheritance polymorphism interface abstract class tutorial",
      [Q("How many classes can a Java class directly extend?", "One", "Two", "Any number", "None", "Java supports single class inheritance but multiple interfaces."),
       Q("What does method overriding mean?", "A subclass supplies its own version of an inherited method", "Two methods share a name with different parameters", "A method is made private", "A method is made static", "Overloading changes parameters; overriding replaces behaviour."),
       Q("What does an interface define?", "A contract of methods a class must implement", "A private data store", "A GUI window", "A database table", "Interfaces specify what a class can do, not how.")],
      "java"),
    L("Collections, Exceptions and Generics",
      "Work with ArrayList, HashMap and HashSet, and handle errors with try-catch.",
      """The Java Collections Framework provides ready-made data structures. `ArrayList` is a resizable list, `HashMap` stores key-value pairs and `HashSet` stores unique values. Generics such as `ArrayList<String>` tell the compiler which type a collection holds, which prevents type errors.

Exceptions signal problems. Code that may fail goes in `try`, matching `catch` blocks handle specific exceptions, and `finally` always runs. Checked exceptions such as `IOException` must be handled or declared with `throws`; unchecked ones such as `NullPointerException` need not be.""",
      """import java.util.*;

public class Demo {
    public static void main(String[] args) {
        ArrayList<String> names = new ArrayList<>();
        names.add("Asha");
        names.add("Ravi");

        HashMap<String, Integer> marks = new HashMap<>();
        marks.put("Asha", 91);
        marks.put("Ravi", 78);

        for (String n : names) {
            System.out.println(n + " -> " + marks.get(n));
        }

        try {
            int result = 10 / (names.size() - 2);
        } catch (ArithmeticException e) {
            System.out.println("Cannot divide by zero");
        }
    }
}""",
      "A library system keeps books in an ArrayList, looks members up by ID in a HashMap and catches errors so a bad input never crashes the app.",
      "Store student names and marks in a HashMap and print the student with the highest marks.",
      ["ArrayList, HashMap and HashSet are core collections.", "Generics enforce element types at compile time.", "try-catch-finally handles exceptions.", "Checked exceptions must be handled or declared."],
      "java collections arraylist hashmap exception handling generics tutorial",
      [Q("Which collection stores unique elements only?", "HashSet", "ArrayList", "LinkedList", "Array", "A Set rejects duplicates."),
       Q("What do generics like ArrayList<String> provide?", "Compile-time type safety", "Faster compilation only", "Automatic sorting", "Thread safety", "The compiler ensures only Strings are added."),
       Q("Which block runs whether or not an exception occurs?", "finally", "catch", "throw", "throws", "finally is for guaranteed clean-up.")],
      "java"),
])

C_LANG = C("c", "C Programming", "terminal", "#5c6bc0",
    "Master the language behind operating systems: memory, pointers, arrays, strings, structures and files.", [
    L("Structure of a C Program",
      "Write, compile and run a C program using variables, types and printf/scanf.",
      """C is a compiled, procedural language that gives direct control over memory. A program's entry point is `int main()`. The line `#include <stdio.h>` adds the standard input/output library, which provides `printf` and `scanf`.

Common types are `int`, `float`, `double` and `char`. Format specifiers tell printf and scanf how to interpret values: `%d` for int, `%f` for float, `%c` for char and `%s` for strings.

You compile with a compiler such as GCC: `gcc hello.c -o hello`, then run `./hello`. `scanf` needs the address of the variable, written `&x`.""",
      """#include <stdio.h>

int main() {
    int age;
    float height = 1.75f;

    printf("Enter your age: ");
    scanf("%d", &age);

    printf("Age: %d, Height: %.2f\\n", age, height);
    return 0;
}""",
      "Operating systems, embedded devices and game engines are written in C because it is fast and close to the hardware.",
      "Write a program that reads two integers and prints their sum, difference and product.",
      ["#include <stdio.h> provides printf and scanf.", "Format specifiers: %d, %f, %c, %s.", "scanf needs &variable.", "main returns 0 on success."],
      "c programming basics printf scanf first program tutorial",
      [Q("Which specifier prints an int with printf?", "%d", "%f", "%c", "%s", "%d is the format specifier for integers."),
       Q("Why does scanf need &x?", "It needs the memory address to store the value", "It converts the value to text", "It declares the variable", "It clears the keyboard buffer", "scanf writes into the variable's address."),
       Q("Which header provides printf?", "stdio.h", "stdlib.h", "string.h", "math.h", "stdio.h covers standard input and output.")],
      "c"),
    L("Control Statements, Loops and Functions",
      "Use if, switch, loops and functions with prototypes.",
      """C has `if`/`else`, `switch`, and the loops `for`, `while` and `do-while`. Conditions treat 0 as false and any non-zero value as true.

Functions break a program into parts. A function has a return type, a name and parameters. If it is defined after `main`, declare a prototype before `main` so the compiler knows its signature. C passes arguments by value, so the function receives a copy.

Recursion is a function calling itself and needs a base case to stop.""",
      """#include <stdio.h>

int factorial(int n);

int main() {
    for (int i = 1; i <= 5; i++) {
        printf("%d! = %d\\n", i, factorial(i));
    }
    return 0;
}

int factorial(int n) {
    if (n <= 1) return 1;
    return n * factorial(n - 1);
}""",
      "Embedded firmware is built from small functions such as readSensor() and updateDisplay() called inside a never-ending loop.",
      "Write a function that checks whether a number is a palindrome and use it in a loop from 100 to 200.",
      ["In C, 0 is false and non-zero is true.", "A prototype declares a function before it is defined.", "Arguments are passed by value.", "Recursion needs a base case."],
      "c programming loops functions recursion tutorial",
      [Q("In C, which value is treated as false?", "0", "1", "-1", "NULL string", "Zero is false; every non-zero value is true."),
       Q("How does C pass function arguments by default?", "By value", "By reference", "By name", "By pointer always", "The function gets copies of the arguments."),
       Q("What stops a recursive function?", "A base case", "A semicolon", "The main function", "A prototype", "Without a base case recursion never terminates.")],
      "c"),
    L("Arrays and Strings",
      "Store sequences of values and work with null-terminated strings.",
      """An array stores a fixed number of values of the same type in consecutive memory: `int a[5];`. Indexes run from 0 to size-1, and C does not check bounds, so going outside the array causes undefined behaviour.

A string in C is an array of `char` ending with the null character `'\\0'`. Because of that, `"Hi"` occupies 3 bytes. Functions from `<string.h>` such as `strlen`, `strcpy`, `strcmp` and `strcat` work on these arrays.

Use `fgets` rather than `gets` to read lines safely.""",
      """#include <stdio.h>
#include <string.h>

int main() {
    int marks[5] = {70, 85, 90, 65, 88};
    int sum = 0;
    for (int i = 0; i < 5; i++) sum += marks[i];
    printf("Average: %.1f\\n", sum / 5.0);

    char name[20] = "NEXVORA";
    printf("%s has %lu letters\\n", name, strlen(name));
    return 0;
}""",
      "Text editors, log parsers and network protocols all manipulate arrays of characters.",
      "Write a program that reverses a string in place and counts its vowels.",
      ["Array indexes start at 0 and are not bounds-checked.", "Strings end with '\\0'.", "strlen, strcpy, strcmp and strcat live in string.h.", "Prefer fgets over gets."],
      "c programming arrays strings tutorial string.h",
      [Q("What marks the end of a C string?", "The null character '\\0'", "A newline", "A space", "A semicolon", "String functions stop at the null terminator."),
       Q("What is the valid index range for int a[5]?", "0 to 4", "1 to 5", "0 to 5", "1 to 4", "An array of size 5 has indexes 0 to 4."),
       Q("Which function returns the length of a string?", "strlen", "sizeof only", "length", "count", "strlen counts characters before '\\0'.")],
      "c"),
    L("Pointers and Dynamic Memory",
      "Use addresses, pointer arithmetic and malloc/free.",
      """A pointer is a variable that stores a memory address. `&x` gives the address of x and `*p` accesses the value stored at address p. Pointers let functions modify the caller's variables and are closely tied to arrays: the name of an array behaves like a pointer to its first element.

Dynamic memory is requested at runtime with `malloc` (from `<stdlib.h>`) and must be released with `free` when no longer needed. Forgetting to free causes a memory leak and using memory after freeing is a serious bug. Always check that malloc did not return `NULL`.""",
      """#include <stdio.h>
#include <stdlib.h>

void increment(int *p) {
    (*p)++;
}

int main() {
    int x = 5;
    increment(&x);
    printf("x = %d\\n", x);          /* 6 */

    int *arr = malloc(3 * sizeof(int));
    if (arr == NULL) return 1;
    for (int i = 0; i < 3; i++) arr[i] = (i + 1) * 10;
    printf("%d %d %d\\n", arr[0], arr[1], arr[2]);
    free(arr);
    return 0;
}""",
      "Operating systems, databases and game engines use pointers and manual memory management to build fast data structures such as linked lists and trees.",
      "Write a swap(int *a, int *b) function and use malloc to create an array whose size the user enters.",
      ["&x is the address; *p is the value at the address.", "Pointers let functions change caller variables.", "malloc allocates; free releases.", "Always check for NULL and never use freed memory."],
      "c pointers malloc free dynamic memory allocation tutorial",
      [Q("What does *p do when p is a pointer?", "Accesses the value stored at the address", "Returns the address of p", "Frees the memory", "Declares a new variable", "The * operator dereferences a pointer."),
       Q("Which function allocates memory at runtime?", "malloc", "alloc_new", "new", "create", "malloc is C's heap allocation function."),
       Q("What happens if you never call free on malloc'd memory?", "A memory leak", "The compiler reports an error", "The memory is freed instantly", "The program becomes faster", "Unfreed memory stays reserved until the program ends.")],
      "c"),
    L("Structures, Files and Preprocessor",
      "Group data with struct and read/write files.",
      """A `struct` groups variables of different types into one unit, such as a student with a name, roll number and marks. Members are accessed with `.` on a variable and with `->` on a pointer to a struct. `typedef` lets you give the struct a shorter name.

File handling uses a `FILE *` pointer. `fopen` opens a file, `fprintf`/`fscanf` write and read formatted text, and `fclose` closes it. Always check that fopen did not return NULL.

The preprocessor handles lines beginning with `#`, for example `#define PI 3.14159` and `#include`.""",
      """#include <stdio.h>

typedef struct {
    char name[30];
    int marks;
} Student;

int main() {
    Student s = {"Divya", 94};
    FILE *f = fopen("student.txt", "w");
    if (f == NULL) return 1;
    fprintf(f, "%s %d\\n", s.name, s.marks);
    fclose(f);

    Student t;
    f = fopen("student.txt", "r");
    if (f == NULL) return 1;
    fscanf(f, "%29s %d", t.name, &t.marks);
    fclose(f);
    printf("%s scored %d\\n", t.name, t.marks);
    return 0;
}""",
      "Record-keeping tools, simple databases and configuration loaders in C store structured records in files using structs.",
      "Create a struct for a book (title, price), save five books to a file and read them back to print the most expensive one.",
      ["struct groups related data of different types.", ". accesses members; -> accesses members through a pointer.", "fopen, fprintf/fscanf, fclose handle text files.", "#define creates a compile-time constant."],
      "c programming structures file handling fopen tutorial",
      [Q("Which operator accesses a member through a struct pointer?", "->", ".", "::", "&", "p->x is shorthand for (*p).x."),
       Q("Which function closes a file?", "fclose", "fend", "close_file", "fstop", "fclose releases the file handle."),
       Q("What does #define PI 3.14 do?", "Creates a preprocessor constant replaced before compiling", "Declares a variable at runtime", "Includes a library", "Defines a function", "The preprocessor substitutes the text before compilation.")],
      "c"),
])

CPP = C("cpp", "C++ Programming", "cpu", "#00599c",
    "Extend C with objects: classes, constructors, inheritance, templates and the Standard Template Library.", [
    L("From C to C++: I/O, References and Namespaces",
      "Use cin/cout, the std namespace, references and the auto keyword.",
      """C++ began as an extension of C and adds object-oriented and generic programming. Input and output use streams: `cout << value` prints and `cin >> variable` reads. These live in the `std` namespace, written `std::cout` or imported with `using namespace std;`.

A reference is an alias for an existing variable, declared with `&`. Passing by reference lets a function change the caller's variable without pointer syntax, and `const &` avoids copying large objects.

The `auto` keyword lets the compiler deduce a variable's type from its initial value.""",
      """#include <iostream>
#include <string>
using namespace std;

void addBonus(int &marks) {
    marks += 5;
}

int main() {
    string name;
    int marks;
    cout << "Name and marks: ";
    cin >> name >> marks;

    addBonus(marks);
    auto message = name + " now has " + to_string(marks);
    cout << message << endl;
    return 0;
}""",
      "Modern desktop software, browsers and trading systems are written in C++ because it gives C-level speed with higher-level abstractions.",
      "Write a function that swaps two integers using references and test it from main.",
      ["cout << prints; cin >> reads.", "std is the standard namespace.", "A reference (&) is an alias, not a copy.", "auto deduces the type from the initialiser."],
      "c++ basics cin cout references namespace tutorial",
      [Q("Which statement reads input in C++?", "cin >> x;", "scanf x;", "input(x);", "read << x;", "cin with the extraction operator >> reads values."),
       Q("What is a reference in C++?", "An alias for an existing variable", "A copy of a variable", "A pointer that can be null", "A function pointer", "A reference refers to the same variable under another name."),
       Q("What does 'using namespace std;' allow?", "Writing cout instead of std::cout", "Faster compilation", "Dynamic typing", "Disabling headers", "It brings standard library names into scope.")],
      "cpp"),
    L("Classes, Constructors and Destructors",
      "Build classes with access specifiers, constructors and destructors.",
      """A class bundles data members and member functions. Access specifiers control visibility: `private` members are hidden, `public` members form the interface. By default class members are private.

A constructor has the same name as the class and runs automatically when an object is created, optionally with an initialiser list: `Student(string n) : name(n) {}`. A destructor, written `~ClassName()`, runs when the object is destroyed and releases resources.

This pairing, known as RAII (resource acquisition is initialisation), ties a resource's life to an object's life and underpins safe C++.""",
      """#include <iostream>
#include <string>
using namespace std;

class Student {
private:
    string name;
    int marks;
public:
    Student(string n, int m) : name(n), marks(m) {
        cout << name << " created\\n";
    }
    ~Student() { cout << name << " destroyed\\n"; }

    bool passed() const { return marks >= 40; }
};

int main() {
    Student s("Ishaan", 72);
    cout << (s.passed() ? "Pass" : "Fail") << endl;
    return 0;
}""",
      "File handles, database connections and locks are wrapped in classes whose destructors automatically release them.",
      "Create a Rectangle class with a constructor, an area() method and a destructor that prints a message.",
      ["Class members are private by default.", "Constructors initialise objects; destructors clean up.", "Initialiser lists set members efficiently.", "RAII ties resource lifetime to object lifetime."],
      "c++ classes objects constructor destructor tutorial",
      [Q("When does a destructor run?", "When the object is destroyed", "When the object is created", "Only when called manually", "When main starts", "Destructors run automatically at the end of an object's lifetime."),
       Q("What is the default access level of class members?", "private", "public", "protected", "global", "In a class, members are private unless stated otherwise."),
       Q("A constructor has which name?", "The same as the class", "init", "new", "construct", "A constructor shares the class name and has no return type.")],
      "cpp"),
    L("Inheritance and Polymorphism",
      "Reuse classes with inheritance and use virtual functions for runtime polymorphism.",
      """C++ supports inheritance with `class Dog : public Animal`. The derived class gains the base class's public and protected members and can add or override behaviour. Unlike Java, C++ allows multiple inheritance.

To get runtime polymorphism, mark the base function `virtual`. Then calling it through a base-class pointer or reference runs the derived version. A base class meant for inheritance should also have a virtual destructor so derived objects are cleaned up correctly.

A function declared `= 0` is pure virtual and makes the class abstract.""",
      """#include <iostream>
using namespace std;

class Shape {
public:
    virtual double area() const = 0;
    virtual ~Shape() {}
};

class Square : public Shape {
    double s;
public:
    Square(double side) : s(side) {}
    double area() const override { return s * s; }
};

class Circle : public Shape {
    double r;
public:
    Circle(double radius) : r(radius) {}
    double area() const override { return 3.14159 * r * r; }
};

int main() {
    Shape *shapes[] = { new Square(3), new Circle(2) };
    for (Shape *p : shapes) {
        cout << p->area() << endl;
        delete p;
    }
}""",
      "Game engines hold many different entities as pointers to a base GameObject and call update() on each, with each type behaving differently.",
      "Create a Vehicle base class with a virtual describe() method and override it in Car and Bike.",
      ["class D : public B declares inheritance.", "virtual enables runtime polymorphism.", "Pure virtual (= 0) makes a class abstract.", "Give polymorphic base classes a virtual destructor."],
      "c++ inheritance virtual functions polymorphism tutorial",
      [Q("Which keyword enables runtime polymorphism for a function?", "virtual", "static", "inline", "friend", "virtual makes the call resolve to the actual object's type."),
       Q("What does '= 0' after a virtual function declaration mean?", "It is pure virtual, making the class abstract", "It returns zero", "It disables the function", "It makes it static", "Pure virtual functions have no implementation in the base class."),
       Q("Does C++ allow a class to inherit from multiple classes?", "Yes", "No", "Only with interfaces", "Only for structs", "C++ supports multiple inheritance.")],
      "cpp"),
    L("Templates and Operator Overloading",
      "Write type-independent code with templates and give operators meaning for your classes.",
      """A template lets you write a function or class once and use it with many types. The compiler generates the right version for each type used: `template <typename T> T maxOf(T a, T b)`. This is called generic programming.

Operator overloading lets your class work with operators such as `+` or `==`. You define a function named `operator+`. Overload operators only when the meaning stays natural, for instance adding two Money or Vector objects.""",
      """#include <iostream>
using namespace std;

template <typename T>
T maxOf(T a, T b) {
    return (a > b) ? a : b;
}

struct Point {
    int x, y;
    Point operator+(const Point &o) const {
        return {x + o.x, y + o.y};
    }
};

int main() {
    cout << maxOf(3, 9) << " " << maxOf(2.5, 1.5) << endl;
    Point p = Point{1, 2} + Point{3, 4};
    cout << p.x << "," << p.y << endl;   // 4,6
}""",
      "Math and graphics libraries use templates for vectors of float or double, and operator overloading makes vector maths read like normal arithmetic.",
      "Write a template function that finds the largest item in an array of any type.",
      ["Templates generate code for each type used.", "typename T is a placeholder type.", "operator+ defines how + works for a class.", "Overload operators only when meaning stays natural."],
      "c++ templates operator overloading generic programming tutorial",
      [Q("What does a template allow?", "One definition that works with many types", "Faster runtime than any other code", "Automatic memory management", "Dynamic typing", "Templates enable generic programming."),
       Q("How is the + operator overloaded for a class?", "By defining operator+", "By defining plus()", "By using #define", "It cannot be overloaded", "Operators are overloaded as functions named operator followed by the symbol."),
       Q("In template <typename T>, what is T?", "A placeholder for a type", "A variable name", "A keyword for tests", "A macro", "The compiler replaces T with the actual type.")],
      "cpp"),
    L("The Standard Template Library (STL)",
      "Use vector, map, set, algorithms and iterators instead of writing everything yourself.",
      """The STL provides tested containers, iterators and algorithms. `vector` is a resizable array, `map` stores sorted key-value pairs, `set` stores unique sorted values, and `unordered_map` offers hash-based lookups. Containers hold any type through templates.

Algorithms such as `sort`, `find`, `count` and `reverse` work on ranges described by iterators, typically `begin()` and `end()`. A range-based for loop `for (auto x : v)` makes traversal simple.

Using STL containers instead of raw arrays and manual memory prevents many bugs.""",
      """#include <iostream>
#include <vector>
#include <map>
#include <algorithm>
using namespace std;

int main() {
    vector<int> v = {5, 2, 9, 1};
    v.push_back(7);
    sort(v.begin(), v.end());
    for (int x : v) cout << x << " ";
    cout << endl;

    map<string, int> marks;
    marks["Asha"] = 90;
    marks["Ravi"] = 76;
    for (auto &entry : marks) {
        cout << entry.first << ": " << entry.second << endl;
    }
}""",
      "Competitive programmers and software engineers rely on the STL to build fast solutions with vectors, sets and maps in a few lines.",
      "Read numbers into a vector, sort them and print the median using STL functions.",
      ["vector is a resizable array.", "map keeps keys sorted; unordered_map uses hashing.", "Algorithms operate on begin()/end() ranges.", "Prefer STL containers over raw arrays."],
      "c++ stl vector map set algorithms tutorial",
      [Q("Which container is a resizable array?", "vector", "map", "set", "pair", "vector grows automatically as items are added."),
       Q("Which STL function sorts a range?", "sort", "order", "arrange", "qsort_range", "std::sort(begin, end) sorts the range."),
       Q("What does std::map store?", "Sorted key-value pairs", "Only unique values", "A single value", "Characters only", "map associates unique keys with values and keeps keys sorted.")],
      "cpp"),
])

COURSES = [PYTHON, JAVA, C_LANG, CPP]
