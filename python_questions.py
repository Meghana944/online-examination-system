
# python_questions.py

# Format: question, options separated by |, correct answer, difficulty

PYTHON_DATA = [
    ("What is Python?", "Programming language|Operating system|Database|Browser", "Programming language", "Easy"),
    ("Who created Python?", "James Gosling|Guido van Rossum|Dennis Ritchie|Bjarne Stroustrup", "Guido van Rossum", "Easy"),
    ("Which extension is used for Python files?", ".java|.html|.py|.css", ".py", "Easy"),
    ("Which function displays output?", "input()|print()|display()|show()", "print()", "Easy"),
    ("Which function accepts user input?", "scan()|read()|input()|get()", "input()", "Easy"),
    ("Which symbol starts a single-line comment?", "//|#|/*|--", "#", "Easy"),
    ("Which data type stores True or False?", "int|str|bool|float", "bool", "Easy"),
    ("What is the output of type(10)?", "str|float|int|bool", "int", "Easy"),
    ("Which is a valid variable name?", "2name|my-name|my_name|class", "my_name", "Easy"),
    ("Which keyword defines a function?", "function|def|fun|define", "def", "Easy"),

    ("What is the output of 10 // 3?", "3.33|3|1|0", "3", "Easy"),
    ("What is the output of 10 % 3?", "3|1|0|10", "1", "Easy"),
    ("What is the output of 2 ** 3?", "5|6|8|9", "8", "Easy"),
    ("Which operator checks equality?", "=|==|!=|>=", "==", "Easy"),
    ("Which operator means logical AND?", "&|&&|and|AND", "and", "Easy"),
    ("Which keyword checks a condition?", "for|if|def|try", "if", "Easy"),
    ("Which keyword handles an alternative condition?", "else|elif|switch|case", "else", "Easy"),
    ("Which loop iterates over a sequence?", "if|while|for|try", "for", "Easy"),
    ("Which statement exits a loop?", "skip|stop|break|pass", "break", "Easy"),
    ("Which statement skips the current iteration?", "break|continue|return|exit", "continue", "Easy"),

    ("Which function returns the length of a sequence?", "count()|size()|len()|length()", "len()", "Easy"),
    ("Which method converts text to uppercase?", "upper()|capitalize()|up()|uppercase()", "upper()", "Easy"),
    ("Which method removes whitespace from both ends?", "trim()|strip()|remove()|clean()", "strip()", "Easy"),
    ("Which operator joins two strings?", "*|+|/|%", "+", "Easy"),
    ("What is the index of the first character in a string?", "1|0|-1|2", "0", "Easy"),
    ("Are Python strings mutable?", "Yes|No|Sometimes|Only numbers", "No", "Medium"),
    ("Which method replaces part of a string?", "change()|replace()|update()|modify()", "replace()", "Easy"),
    ("Which method splits a string into a list?", "divide()|split()|separate()|cut()", "split()", "Easy"),
    ("Which method joins list elements into a string?", "combine()|join()|merge()|append()", "join()", "Medium"),
    ("What does 'hello'.find('e') return?", "0|1|2|-1", "1", "Easy"),

    ("Which brackets create a list?", "()|{}|[]|<>", "[]", "Easy"),
    ("Which brackets create a tuple?", "()|{}|[]|<>", "()", "Easy"),
    ("Which collection stores unique elements?", "List|Tuple|Set|String", "Set", "Easy"),
    ("Which collection stores key-value pairs?", "List|Tuple|Set|Dictionary", "Dictionary", "Easy"),
    ("Which list method adds one element at the end?", "add()|append()|insert()|extend()", "append()", "Easy"),
    ("Which list method removes the last element by default?", "delete()|remove()|pop()|clear()", "pop()", "Easy"),
    ("Which list method sorts elements in place?", "order()|sort()|sorted()|arrange()", "sort()", "Easy"),
    ("Which function returns a new sorted list?", "sort()|sorted()|order()|arrange()", "sorted()", "Medium"),
    ("Which method removes all list elements?", "remove()|pop()|clear()|delete()", "clear()", "Easy"),
    ("Can a tuple be changed after creation?", "Yes|No|Only strings|Only integers", "No", "Easy"),

    ("Which method adds an item to a set?", "append()|add()|insert()|push()", "add()", "Easy"),
    ("Which method removes an item from a dictionary?", "delete()|discard()|pop()|remove()", "pop()", "Medium"),
    ("Which dictionary method returns all keys?", "values()|items()|keys()|get()", "keys()", "Easy"),
    ("Which method safely accesses a dictionary value?", "find()|get()|search()|value()", "get()", "Easy"),
    ("Can a dictionary have duplicate keys?", "Yes|No|Only strings|Only integers", "No", "Medium"),
    ("What does len([1, 2, 3]) return?", "2|3|4|1", "3", "Easy"),
    ("What is the output of [1, 2] + [3, 4]?", "[1, 2, 3, 4]|[4, 6]|[1, 2]|Error", "[1, 2, 3, 4]", "Medium"),
    ("What is the output of [1, 2] * 2?", "[1, 2, 2]|[2, 4]|[1, 2, 1, 2]|Error", "[1, 2, 1, 2]", "Medium"),
    ("Which slice selects the first two elements?", "[0:2]|[1:2]|[2:0]|[1:3]", "[0:2]", "Medium"),
    ("What is the output of list(range(3))?", "[1, 2, 3]|[0, 1, 2]|[0, 1, 2, 3]|[3]", "[0, 1, 2]", "Easy"),

    ("What is the default return value of a function without return?", "0|False|None|Empty string", "None", "Medium"),
    ("Which keyword sends a value back from a function?", "print|return|yield|break", "return", "Easy"),
    ("What are *args used for?", "Keyword arguments|Variable positional arguments|Global variables|Class methods", "Variable positional arguments", "Medium"),
    ("What are **kwargs used for?", "Variable keyword arguments|Variable integers|Loop arguments|Default values", "Variable keyword arguments", "Medium"),
    ("What is a lambda function?", "A loop|An anonymous function|A class|A module", "An anonymous function", "Medium"),
    ("Which function applies an operation to every item in an iterable?", "filter()|map()|reduce()|zip()", "map()", "Medium"),
    ("Which function selects items based on a condition?", "map()|filter()|sum()|sorted()", "filter()", "Medium"),
    ("Which keyword creates a generator?", "return|yield|generate|async", "yield", "Medium"),
    ("What is recursion?", "A function calling itself|A class importing itself|A loop ending|A variable changing", "A function calling itself", "Medium"),
    ("What is the scope of a local variable?", "Entire program|Inside its function or block context|All modules|Every class", "Inside its function or block context", "Medium"),

    ("Which keyword defines a class?", "object|class|struct|define", "class", "Easy"),
    ("What is an object?", "An instance of a class|A function|A module|A variable only", "An instance of a class", "Easy"),
    ("Which method is commonly used as a constructor?", "__init__()|__main__()|__start__()|__newclass__()", "__init__()", "Medium"),
    ("What does self represent in an instance method?", "The current instance|The parent class|A global variable|A module", "The current instance", "Medium"),
    ("Which concept allows a class to acquire features of another class?", "Encapsulation|Inheritance|Polymorphism|Abstraction", "Inheritance", "Easy"),
    ("Which concept means one interface can have different implementations?", "Inheritance|Polymorphism|Compilation|Iteration", "Polymorphism", "Medium"),
    ("Which function checks whether an object belongs to a class?", "typecheck()|isinstance()|belongs()|classof()", "isinstance()", "Medium"),
    ("Which method provides a developer-friendly object representation?", "__repr__()|__len__()|__add__()|__call__()", "__repr__()", "Hard"),
    ("Which decorator defines a static method?", "@staticmethod|@classmethod|@property|@abstractmethod", "@staticmethod", "Medium"),
    ("Which decorator defines a class method?", "@staticmethod|@classmethod|@property|@method", "@classmethod", "Medium"),

    ("Which block handles exceptions?", "try|except|finally|raise", "except", "Easy"),
    ("Which keyword manually raises an exception?", "throw|raise|error|except", "raise", "Medium"),
    ("Which block executes whether an exception occurs or not?", "try|except|else|finally", "finally", "Medium"),
    ("Which exception occurs when dividing by zero?", "ValueError|TypeError|ZeroDivisionError|NameError", "ZeroDivisionError", "Easy"),
    ("Which exception occurs when a variable is not defined?", "NameError|IndexError|KeyError|ImportError", "NameError", "Easy"),
    ("Which exception occurs when a list index is out of range?", "KeyError|IndexError|ValueError|TypeError", "IndexError", "Easy"),
    ("Which keyword creates a custom exception class hierarchy?", "exception|raise|class|error", "class", "Medium"),
    ("Which block can run when no exception occurs?", "else|finally|except|raise", "else", "Medium"),
    ("What is exception handling used for?", "Managing runtime errors|Sorting lists|Creating variables|Compiling code", "Managing runtime errors", "Easy"),
    ("Which exception occurs for an invalid value of a correct type?", "TypeError|ValueError|NameError|KeyError", "ValueError", "Medium"),

    ("Which function opens a file?", "file()|open()|read()|load()", "open()", "Easy"),
    ("Which mode opens a file for reading?", "w|a|r|x", "r", "Easy"),
    ("Which mode opens a file for writing and overwrites it?", "r|w|a|x", "w", "Easy"),
    ("Which mode adds content to the end of a file?", "r|w|a|x", "a", "Easy"),
    ("Which method reads the entire file content?", "read()|readline()|write()|append()", "read()", "Easy"),
    ("Which method reads one line from a file?", "read()|readline()|readlines()|write()", "readline()", "Easy"),
    ("Which method writes text to a file?", "read()|write()|input()|append()", "write()", "Easy"),
    ("Why use the with statement for files?", "Automatic resource cleanup|Faster loops|Sorting files|Creating classes", "Automatic resource cleanup", "Medium"),
    ("Which module provides JSON support?", "csv|json|math|os", "json", "Easy"),
    ("Which function converts a JSON string into a Python object?", "json.dumps()|json.loads()|json.write()|json.open()", "json.loads()", "Medium"),

    ("Which keyword imports a module?", "include|using|import|require", "import", "Easy"),
    ("Which module provides mathematical functions?", "random|math|os|sys", "math", "Easy"),
    ("Which function generates a random integer?", "random.number()|random.randint()|random.int()|rand()", "random.randint()", "Medium"),
    ("Which module provides operating-system functions?", "sys|os|math|time", "os", "Easy"),
    ("What does pip install do?", "Installs Python packages|Runs Python files|Creates classes|Deletes modules", "Installs Python packages", "Easy"),
    ("What is a virtual environment?", "An isolated Python environment|A Python loop|A database|A compiler", "An isolated Python environment", "Medium"),
    ("What is PEP 8?", "Python style guide|Python database|Python compiler|Python framework", "Python style guide", "Medium"),
    ("What does __name__ == '__main__' check?", "Whether a file runs as the main program|Whether a class exists|Whether a module is installed|Whether a function is private", "Whether a file runs as the main program", "Medium"),
    ("Which built-in function returns the largest item?", "min()|max()|sum()|len()", "max()", "Easy"),
    ("Which built-in function combines iterable elements into one result?", "map()|filter()|zip()|sum()", "sum()", "Easy"),

    ("What is list comprehension?", "A concise way to create lists|A file format|A class constructor|An exception", "A concise way to create lists", "Medium"),
    ("What does enumerate() provide?", "Index and value pairs|Only values|Only indexes|Sorted values", "Index and value pairs", "Medium"),
    ("What does zip() do?", "Combines corresponding items from iterables|Sorts a list|Deletes duplicates|Creates a dictionary only", "Combines corresponding items from iterables", "Medium"),
    ("What is the GIL in CPython?", "Global Interpreter Lock|General Import Library|Global Integer List|Graphical Interface Layer", "Global Interpreter Lock", "Hard"),
    ("Which module supports regular expressions?", "regex|re|pattern|match", "re", "Medium"),
    ("What is a decorator?", "A callable that modifies or extends another callable|A loop|A data type|A file mode", "A callable that modifies or extends another callable", "Hard"),
    ("What does the is operator check?", "Object identity|Value equality|Data type only|String length", "Object identity", "Medium"),
    ("Which value represents the absence of a value?", "0|False|None|Empty list", "None", "Easy"),
    ("What is a shallow copy?", "A copy that shares references to nested objects|A fully independent deep copy|A sorted copy|A read-only copy", "A copy that shares references to nested objects", "Hard"),
    ("Which module provides tools for deep copying objects?", "copy|deep|object|memory", "copy", "Medium")
]


def get_python_questions():
    questions = []

    for question, options, answer, difficulty in PYTHON_DATA:
        questions.append({
            "question": question,
            "options": options.split("|"),
            "answer": answer,
            "difficulty": difficulty
        })

    return questions


if __name__ == "__main__":
    print("Python questions:", len(get_python_questions()))
