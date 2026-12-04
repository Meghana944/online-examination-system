
JAVA_DATA = [
    # 1-10: Java Basics
    ("Who developed Java?", "James Gosling|Dennis Ritchie|Guido van Rossum|Bjarne Stroustrup", "James Gosling", "Easy"),
    ("Which keyword is used to define a class?", "class|define|struct|object", "class", "Easy"),
    ("Which method is the entry point of Java?", "start()|main()|run()|execute()", "main()", "Easy"),
    ("Which extension is used for Java source files?", ".class|.java|.js|.txt", ".java", "Easy"),
    ("Which command compiles Java code?", "java|javac|javadoc|jar", "javac", "Easy"),
    ("Which command runs compiled Java code?", "javac|java|compile|runjava", "java", "Easy"),
    ("Which data type stores true or false?", "int|boolean|char|float", "boolean", "Easy"),
    ("Which is the default value of an int instance variable?", "null|0|1|false", "0", "Easy"),
    ("Which symbol terminates a Java statement?", ":|.|;|,", ";", "Easy"),
    ("Which package is automatically imported in Java?", "java.util|java.io|java.lang|java.net", "java.lang", "Easy"),

    # 11-20: Data Types and Operators
    ("Which data type stores a single character?", "String|char|int|boolean", "char", "Easy"),
    ("Which data type stores decimal values with double precision?", "int|float|double|long", "double", "Easy"),
    ("What is the size of int in Java?", "8 bits|16 bits|32 bits|64 bits", "32 bits", "Easy"),
    ("Which operator is used for remainder?", "/|%|*|//", "%", "Easy"),
    ("Which operator checks equality?", "=|==|!=|===", "==", "Easy"),
    ("Which operator represents logical AND?", "|||&&|!|&", "&&", "Easy"),
    ("Which keyword declares a constant variable?", "static|final|const|fixed", "final", "Easy"),
    ("Which type conversion is automatic?", "Narrowing|Widening|Casting|Parsing", "Widening", "Medium"),
    ("What is the result of 10 / 3 in integer division?", "3.33|3|4|1", "3", "Easy"),
    ("Which operator increments a variable by one?", "+|++|--|**", "++", "Easy"),

    # 21-30: Control Statements and Loops
    ("Which statement is used for decision making?", "if|break|continue|return", "if", "Easy"),
    ("Which loop executes at least once?", "for|while|do-while|nested for", "do-while", "Easy"),
    ("Which statement exits a loop?", "skip|continue|break|pass", "break", "Easy"),
    ("Which statement skips the current iteration?", "break|continue|exit|return", "continue", "Easy"),
    ("Which loop is commonly used when iterations are known?", "for|while|do-while|switch", "for", "Easy"),
    ("Which statement supports multiple choices?", "if|switch|for|while", "switch", "Easy"),
    ("What is an infinite loop?", "Loop that never starts|Loop that never ends|Loop with one iteration|Loop with no condition", "Loop that never ends", "Easy"),
    ("Which keyword exits a method and optionally returns a value?", "break|continue|return|exit", "return", "Easy"),
    ("Can a for loop be nested inside another for loop?", "Yes|No|Only in C|Only with arrays", "Yes", "Easy"),
    ("Which keyword is used for an alternative condition?", "else|case|default|catch", "else", "Easy"),

    # 31-40: OOP Concepts
    ("Which concept combines data and methods?", "Inheritance|Encapsulation|Compilation|Iteration", "Encapsulation", "Medium"),
    ("Which concept allows one class to acquire another class properties?", "Polymorphism|Inheritance|Abstraction|Overloading", "Inheritance", "Easy"),
    ("Which concept means one interface with many forms?", "Encapsulation|Inheritance|Polymorphism|Compilation", "Polymorphism", "Easy"),
    ("Which concept hides implementation details?", "Abstraction|Inheritance|Iteration|Casting", "Abstraction", "Medium"),
    ("Which keyword creates an object?", "class|new|this|static", "new", "Easy"),
    ("What is a blueprint for creating objects?", "Method|Class|Variable|Package", "Class", "Easy"),
    ("An object is an instance of what?", "Method|Class|Package|Interface", "Class", "Easy"),
    ("Which keyword refers to the current object?", "super|this|self|current", "this", "Medium"),
    ("Which keyword refers to the parent class?", "this|parent|super|base", "super", "Medium"),
    ("Which OOP feature supports code reusability?", "Inheritance|Compilation|Casting|Looping", "Inheritance", "Easy"),

    # 41-50: Constructors and Methods
    ("What is a constructor?", "A variable|A special method used to initialize objects|A package|An interface", "A special method used to initialize objects", "Easy"),
    ("What must a constructor name match?", "Package name|Class name|Method name|Object name", "Class name", "Easy"),
    ("Does a constructor have a return type?", "Yes|No|Only int|Only void", "No", "Easy"),
    ("Which constructor takes no arguments?", "Parameterized|Default|Copy|Static", "Default", "Easy"),
    ("What is method overloading?", "Same method name with different parameters|Different method names|Changing return type only|Deleting a method", "Same method name with different parameters", "Medium"),
    ("What is method overriding?", "Defining a parent method again in child class|Creating two constructors|Changing a variable|Creating a package", "Defining a parent method again in child class", "Medium"),
    ("Which keyword is used to call a parent constructor?", "this|super|parent|base", "super", "Medium"),
    ("Can constructors be overloaded?", "Yes|No|Only in abstract classes|Only in interfaces", "Yes", "Easy"),
    ("Which keyword defines a method that belongs to the class?", "final|static|super|this", "static", "Easy"),
    ("Which access modifier allows access only within the same class?", "public|protected|private|default", "private", "Easy"),

    # 51-60: Inheritance and Interfaces
    ("Which keyword is used for class inheritance?", "implements|extends|inherits|super", "extends", "Easy"),
    ("Which keyword is used to implement an interface?", "extends|implements|interface|instanceof", "implements", "Easy"),
    ("Can Java classes extend multiple classes?", "Yes|No|Only abstract classes|Only final classes", "No", "Medium"),
    ("Can a class implement multiple interfaces?", "Yes|No|Only one|Only two", "Yes", "Medium"),
    ("Which keyword prevents class inheritance?", "static|final|private|abstract", "final", "Medium"),
    ("Can an abstract class be instantiated directly?", "Yes|No|Only once|Only with new", "No", "Easy"),
    ("Which keyword declares an abstract class?", "abstract|interface|virtual|static", "abstract", "Easy"),
    ("Can an interface contain abstract methods?", "Yes|No|Only constructors|Only variables", "Yes", "Easy"),
    ("Which relationship represents an IS-A relationship?", "Inheritance|Composition|Association|Aggregation", "Inheritance", "Medium"),
    ("Which relationship represents a HAS-A relationship?", "Inheritance|Composition|Overloading|Overriding", "Composition", "Medium"),

    # 61-70: Strings and Arrays
    ("Which class represents an immutable string?", "String|StringBuilder|StringBuffer|Character", "String", "Easy"),
    ("Which method returns the length of a string?", "size()|length()|count()|getSize()", "length()", "Easy"),
    ("Which method compares string contents?", "==|equals()|compare()|same()", "equals()", "Easy"),
    ("Which class allows mutable strings?", "String|StringBuilder|Integer|Character", "StringBuilder", "Medium"),
    ("Which method converts a string to uppercase?", "upper()|toUpperCase()|uppercase()|capital()", "toUpperCase()", "Easy"),
    ("Which index does an array start with?", "0|1|-1|2", "0", "Easy"),
    ("Which property gives the size of an array?", "length()|size|length|count()", "length", "Easy"),
    ("Which keyword creates an array?", "array|new|create|alloc", "new", "Easy"),
    ("What happens when accessing an invalid array index?", "Returns zero|ArrayIndexOutOfBoundsException|Returns null|Compilation always fails", "ArrayIndexOutOfBoundsException", "Medium"),
    ("Which method sorts an array using the Arrays utility class?", "Arrays.sort()|Arrays.order()|Array.sorting()|sort.array()", "Arrays.sort()", "Medium"),

    # 71-80: Exception Handling
    ("Which block contains code that may cause an exception?", "catch|try|finally|throw", "try", "Easy"),
    ("Which block handles an exception?", "try|catch|final|throws", "catch", "Easy"),
    ("Which block usually executes whether an exception occurs or not?", "try|catch|finally|throw", "finally", "Easy"),
    ("Which keyword explicitly throws an exception?", "throws|throw|catch|final", "throw", "Medium"),
    ("Which keyword declares exceptions a method may pass to its caller?", "throw|throws|catch|try", "throws", "Medium"),
    ("Which exception occurs when dividing an integer by zero?", "IOException|ArithmeticException|NullPointerException|NumberFormatException", "ArithmeticException", "Easy"),
    ("Which exception occurs when using a null reference improperly?", "IOException|NullPointerException|ArithmeticException|ClassNotFoundException", "NullPointerException", "Easy"),
    ("Which is a checked exception?", "IOException|ArithmeticException|NullPointerException|ArrayIndexOutOfBoundsException", "IOException", "Medium"),
    ("Which is the parent class of exceptions and errors?", "Object|Throwable|Exception|RuntimeException", "Throwable", "Medium"),
    ("Can one try block have multiple catch blocks?", "Yes|No|Only two|Only one", "Yes", "Easy"),

    # 81-90: Collections and Generics
    ("Which interface represents an ordered collection?", "List|Set|Map|Queue only", "List", "Medium"),
    ("Which collection does not allow duplicate elements?", "ArrayList|HashSet|LinkedList|Vector", "HashSet", "Easy"),
    ("Which collection stores key-value pairs?", "List|Set|Map|Stack", "Map", "Easy"),
    ("Which class provides a resizable array?", "ArrayList|HashMap|HashSet|TreeMap", "ArrayList", "Easy"),
    ("Which class stores key-value pairs using hashing?", "ArrayList|HashMap|HashSet|LinkedList", "HashMap", "Medium"),
    ("Which collection generally maintains insertion order and allows duplicates?", "HashSet|ArrayList|TreeSet|HashMap", "ArrayList", "Medium"),
    ("Which interface is commonly used to traverse collections?", "Iterator|Runnable|Serializable|Comparable", "Iterator", "Medium"),
    ("Which symbol is used to specify a generic type parameter?", "<>|{}|[]|()", "<>", "Medium"),
    ("Which collection sorts elements in natural order?", "HashSet|TreeSet|ArrayList|LinkedList", "TreeSet", "Medium"),
    ("Which interface represents a first-in-first-out collection?", "Queue|Set|Map|List", "Queue", "Medium"),

    # 91-100: Multithreading and Advanced Basics
    ("Which method starts a new thread?", "run()|start()|execute()|begin()", "start()", "Medium"),
    ("Which interface can be used to define a thread task?", "Runnable|Serializable|Comparable|Cloneable", "Runnable", "Medium"),
    ("Which method contains the task executed by a thread?", "start()|run()|main()|stop()", "run()", "Easy"),
    ("Which keyword helps control access to shared data between threads?", "volatile|transient|native|strictfp", "volatile", "Medium"),
    ("Which method pauses a thread for a specified time?", "wait()|sleep()|pause()|hold()", "sleep()", "Medium"),
    ("Which keyword is used to handle concurrent access to a method or block?", "static|synchronized|final|volatile", "synchronized", "Medium"),
    ("What is JVM?", "Java Variable Method|Java Virtual Machine|Java Verified Module|Java Visual Model", "Java Virtual Machine", "Easy"),
    ("What is JDK?", "Java Development Kit|Java Design Keyword|Java Data Kernel|Java Debug Key", "Java Development Kit", "Easy"),
    ("What is JRE?", "Java Runtime Environment|Java Remote Editor|Java Read Engine|Java Resource Extension", "Java Runtime Environment", "Easy"),
    ("Which feature allows Java bytecode to run on different platforms with a compatible JVM?", "Platform independence|Multiple inheritance|Operator overloading|Pointer arithmetic", "Platform independence", "Medium")
]


def get_java_questions():
    questions = []

    for question, options, answer, difficulty in JAVA_DATA:
        questions.append({
            "question": question,
            "options": options.split("|"),
            "answer": answer,
            "difficulty": difficulty
        })

    return questions


if __name__ == "__main__":
    print("Java questions:", len(get_java_questions()))
