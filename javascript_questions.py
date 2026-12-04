
# javascript_questions.py

JAVASCRIPT_DATA = [
    ("What is JavaScript?", "Programming language|Markup language|Database|Operating system", "Programming language", "Easy"),
    ("Which tag includes JavaScript in HTML?", "<js>|<script>|<javascript>|<code>", "<script>", "Easy"),
    ("Which keyword declares a block-scoped variable?", "var|let|define|int", "let", "Easy"),
    ("Which keyword declares a variable that cannot be reassigned?", "var|let|const|static", "const", "Easy"),
    ("Which keyword was traditionally used to declare variables?", "var|let|const|define", "var", "Easy"),
    ("Which function displays a message in the console?", "print()|console.log()|display()|echo()", "console.log()", "Easy"),
    ("Which function displays an alert box?", "alert()|prompt()|confirm()|message()", "alert()", "Easy"),
    ("Which function accepts input through a browser dialog?", "alert()|prompt()|input()|read()", "prompt()", "Easy"),
    ("Which operator checks strict equality?", "==|===|=|!=", "===", "Easy"),
    ("Which operator assigns a value?", "==|===|=|!=", "=", "Easy"),

    ("Which data type represents true or false?", "String|Number|Boolean|Object", "Boolean", "Easy"),
    ("Which operator checks the data type of a value?", "typeof|type|instance|check", "typeof", "Easy"),
    ("What is the result of typeof 'Hello'?", "number|string|boolean|object", "string", "Easy"),
    ("What is the result of typeof 25?", "string|number|boolean|undefined", "number", "Easy"),
    ("Which value represents an intentional absence of an object value?", "undefined|null|NaN|false", "null", "Medium"),
    ("What is the value of an uninitialized variable?", "null|0|undefined|false", "undefined", "Easy"),
    ("Which operator represents logical AND?", "|||&&|!|&", "&&", "Easy"),
    ("Which operator represents logical OR?", "&&|||!|^", "||", "Easy"),
    ("Which operator represents logical NOT?", "&&|||!|==", "!", "Easy"),
    ("Which operator calculates the remainder?", "/|%|*|//", "%", "Easy"),

    ("Which operator checks whether two values are not equal in value or type?", "!=|!==|==|===", "!==", "Medium"),
    ("Which statement executes code when a condition is true?", "for|if|switch|while", "if", "Easy"),
    ("Which keyword provides an alternative condition?", "else|case|break|continue", "else", "Easy"),
    ("Which statement is useful for multiple matching cases?", "if|switch|for|try", "switch", "Easy"),
    ("Which loop executes while a condition is true?", "for|while|switch|if", "while", "Easy"),
    ("Which loop runs at least once before checking its condition?", "for|while|do...while|for...in", "do...while", "Medium"),
    ("Which keyword exits a loop?", "continue|break|stop|exit", "break", "Easy"),
    ("Which keyword skips the current loop iteration?", "break|continue|return|skip", "continue", "Easy"),
    ("Which loop is commonly used to iterate over array values?", "for...of|for...in only|switch|if", "for...of", "Medium"),
    ("Which loop iterates over enumerable property keys?", "for...of|for...in|while|do...while", "for...in", "Medium"),

    ("Which keyword declares a function?", "function|method|define|func", "function", "Easy"),
    ("How do you call a function named greet?", "call greet|greet()|function greet|run greet", "greet()", "Easy"),
    ("Which keyword sends a value back from a function?", "print|return|break|yield", "return", "Easy"),
    ("What is an anonymous function?", "A function without a name|A function without parameters|A function inside a loop|A function that returns nothing", "A function without a name", "Medium"),
    ("Which symbol is used in arrow functions?", "->|=>|==|::", "=>", "Easy"),
    ("What is a callback function?", "A function passed to another function|A function without a name only|A function that runs once|A class method", "A function passed to another function", "Medium"),
    ("What is a default parameter?", "A parameter with a predefined value|A global variable|A return value|A loop variable", "A parameter with a predefined value", "Medium"),
    ("What does a closure allow a function to access?", "Variables from its outer lexical scope|Only global variables|Only local variables|HTML elements only", "Variables from its outer lexical scope", "Hard"),
    ("What is a higher-order function?", "A function that accepts or returns functions|A function with many lines|A function without parameters|A function inside a class only", "A function that accepts or returns functions", "Hard"),
    ("Which keyword pauses an async function until a promise settles?", "wait|await|pause|hold", "await", "Medium"),

    ("Which brackets create an array?", "()|{}|[]|<>", "[]", "Easy"),
    ("Which property returns the number of elements in an array?", "size|length|count|total", "length", "Easy"),
    ("Which method adds an element to the end of an array?", "push()|pop()|shift()|unshift()", "push()", "Easy"),
    ("Which method removes the last array element?", "push()|pop()|shift()|slice()", "pop()", "Easy"),
    ("Which method adds an element to the beginning of an array?", "push()|pop()|shift()|unshift()", "unshift()", "Easy"),
    ("Which method removes the first array element?", "shift()|pop()|push()|splice()", "shift()", "Easy"),
    ("Which method creates a new array by transforming each element?", "filter()|map()|reduce()|find()", "map()", "Medium"),
    ("Which method selects elements that satisfy a condition?", "map()|filter()|forEach()|join()", "filter()", "Medium"),
    ("Which method reduces an array to a single value?", "map()|filter()|reduce()|slice()", "reduce()", "Medium"),
    ("Which method checks whether at least one element satisfies a condition?", "every()|some()|find()|map()", "some()", "Medium"),

    ("Which method checks whether all elements satisfy a condition?", "some()|every()|filter()|find()", "every()", "Medium"),
    ("Which method returns the first matching element?", "find()|filter()|map()|sort()", "find()", "Medium"),
    ("Which method returns a shallow copy of part of an array?", "splice()|slice()|push()|shift()", "slice()", "Medium"),
    ("Which method can add or remove elements at a specific array position?", "slice()|splice()|map()|join()", "splice()", "Medium"),
    ("Which method converts array elements into a string?", "join()|split()|concat()|push()", "join()", "Easy"),
    ("Which method sorts an array in place?", "sort()|sorted()|order()|arrange()", "sort()", "Easy"),
    ("Which method reverses an array in place?", "reverse()|backward()|flip()|invert()", "reverse()", "Easy"),
    ("Which method combines two or more arrays?", "concat()|join()|merge()|combine()", "concat()", "Easy"),
    ("Which method executes a function for each array element?", "forEach()|map()|reduce()|filter()", "forEach()", "Medium"),
    ("Which method checks whether an array contains a value?", "includes()|contains()|has()|findAll()", "includes()", "Easy"),

    ("Which brackets define an object literal?", "[]|()|{}|<>", "{}", "Easy"),
    ("How are object properties commonly accessed?", "Using dot notation|Using hash notation|Using angle brackets|Using slash notation", "Using dot notation", "Easy"),
    ("Which operator accesses a property dynamically?", ".|[]|#|@", "[]", "Medium"),
    ("Which keyword refers to the current object context in a method?", "self|this|current|object", "this", "Medium"),
    ("Which method returns an object's property keys?", "Object.keys()|Object.values()|Object.entries()|Object.get()", "Object.keys()", "Medium"),
    ("Which method returns an object's property values?", "Object.keys()|Object.values()|Object.entries()|Object.get()", "Object.values()", "Medium"),
    ("Which method returns key-value pairs as arrays?", "Object.keys()|Object.values()|Object.entries()|Object.pairs()", "Object.entries()", "Medium"),
    ("Which operator checks whether an object has a property in its prototype chain?", "in|of|has|contains", "in", "Medium"),
    ("Which syntax creates a class?", "class MyClass {}|create MyClass {}|object MyClass {}|define MyClass {}", "class MyClass {}", "Easy"),
    ("Which keyword creates a new class instance?", "create|new|instance|make", "new", "Easy"),

    ("Which method is commonly used as a class constructor?", "constructor()|init()|create()|start()", "constructor()", "Medium"),
    ("Which keyword extends a class in JavaScript?", "inherits|extends|implements|superclass", "extends", "Medium"),
    ("Which keyword calls the parent class constructor?", "this|parent|super|base", "super", "Medium"),
    ("Which keyword declares a class method as static?", "static|const|final|private", "static", "Medium"),
    ("Which syntax creates a template literal?", "Single quotes|Double quotes|Backticks|Parentheses", "Backticks", "Easy"),
    ("Which syntax inserts an expression into a template literal?", "${expression}|#{expression}|&{expression}|(expression)", "${expression}", "Medium"),
    ("Which operator spreads iterable elements?", "...|***|&&|=>", "...", "Medium"),
    ("Which syntax collects remaining function arguments?", "...args|**args|&&args|args...", "...args", "Medium"),
    ("Which keyword imports named exports from a module?", "require|import|include|using", "import", "Medium"),
    ("Which keyword makes a value available from a module?", "send|export|share|public", "export", "Medium"),

    ("What is the DOM?", "Document Object Model|Data Object Method|Digital Output Model|Document Order Method", "Document Object Model", "Easy"),
    ("Which method selects an element by its ID?", "getElementById()|queryAll()|getByClass()|selectId()", "getElementById()", "Easy"),
    ("Which method selects the first matching CSS selector?", "querySelector()|querySelectorAll()|getElementsByClassName()|getAll()", "querySelector()", "Medium"),
    ("Which method selects all matching CSS selectors?", "querySelector()|querySelectorAll()|getElementById()|selectOne()", "querySelectorAll()", "Medium"),
    ("Which property changes the text content of an element?", "textContent|textStyle|innerTextOnly|contentText", "textContent", "Easy"),
    ("Which property can read or set HTML markup inside an element?", "innerHTML|textContent|outerText|htmlText", "innerHTML", "Easy"),
    ("Which method creates a new HTML element?", "createElement()|newElement()|makeElement()|addElement()", "createElement()", "Easy"),
    ("Which method adds a child node to an element?", "appendChild()|removeChild()|deleteChild()|replaceNode()", "appendChild()", "Medium"),
    ("Which method removes an element from the DOM?", "remove()|delete()|erase()|clear()", "remove()", "Easy"),
    ("Which property changes an element's CSS class name?", "className|styleName|cssName|classStyle", "className", "Easy"),

    ("Which method adds an event listener?", "addEventListener()|attachEvent()|addEvent()|listen()", "addEventListener()", "Easy"),
    ("Which event occurs when a user clicks an element?", "change|click|submit|load", "click", "Easy"),
    ("Which event occurs when a form is submitted?", "click|submit|change|input", "submit", "Easy"),
    ("Which event occurs when an input value changes?", "change|load|resize|scroll", "change", "Easy"),
    ("Which event occurs when a webpage finishes loading?", "load|click|submit|focus", "load", "Easy"),
    ("Which method prevents the default browser action for an event?", "preventDefault()|stopDefault()|cancelAction()|removeEvent()", "preventDefault()", "Medium"),
    ("Which method stops an event from propagating?", "stopPropagation()|preventDefault()|stopEvent()|cancelBubble()", "stopPropagation()", "Medium"),
    ("Which object represents the event currently being handled?", "event|window|document|screen", "event", "Medium"),
    ("Which property accesses the element that triggered an event?", "event.target|event.source|event.origin|event.element", "event.target", "Medium"),
    ("Which property can show which keyboard key was pressed?", "event.key|event.codeName|event.input|event.character", "event.key", "Medium"),

    ("What is a Promise in JavaScript?", "An object representing a future result of an asynchronous operation|A loop|A class constructor only|A variable declaration", "An object representing a future result of an asynchronous operation", "Medium"),
    ("Which method handles a fulfilled Promise?", "then()|catch()|finally()|done()", "then()", "Medium"),
    ("Which method handles a rejected Promise?", "then()|catch()|finally()|error()", "catch()", "Medium"),
    ("Which method runs after a Promise settles, regardless of outcome?", "then()|catch()|finally()|complete()", "finally()", "Medium"),
    ("Which keyword declares an asynchronous function?", "async|await|promise|defer", "async", "Easy"),
    ("What does fetch() commonly return?", "A Promise|A string|An array|A DOM element", "A Promise", "Medium"),
    ("Which method converts a response body to JSON?", "json()|parse()|toJSON()|convert()", "json()", "Medium"),
    ("Which API schedules a function to run after a delay?", "setTimeout()|setInterval()|clearTimeout()|requestAnimationFrame()", "setTimeout()", "Easy"),
    ("Which API repeatedly runs a function at a specified interval?", "setTimeout()|setInterval()|clearInterval()|delay()", "setInterval()", "Easy"),
    ("Which method converts a JSON string into a JavaScript value?", "JSON.parse()|JSON.stringify()|JSON.convert()|JSON.read()", "JSON.parse()", "Medium"),

    ("Which method converts a JavaScript value into a JSON string?", "JSON.parse()|JSON.stringify()|JSON.encode()|JSON.convert()", "JSON.stringify()", "Medium"),
    ("Which storage keeps data after the browser is closed?", "localStorage|sessionStorage|temporary variable|DOM storage only", "localStorage", "Easy"),
    ("Which storage normally lasts only for the current browser tab session?", "localStorage|sessionStorage|permanentStorage|cookieForever", "sessionStorage", "Easy"),
    ("Which method stores a value in localStorage?", "setItem()|getItem()|removeItem()|clearItem()", "setItem()", "Easy"),
    ("Which method retrieves a value from localStorage?", "setItem()|getItem()|removeItem()|saveItem()", "getItem()", "Easy"),
    ("Which method removes all items from localStorage?", "removeItem()|deleteAll()|clear()|reset()", "clear()", "Easy"),
    ("What does NaN mean?", "Not a Number|New and Null|No assigned Name|Negative Number", "Not a Number", "Easy"),
    ("Which function converts a string to an integer?", "parseInt()|parseFloat()|toString()|NumberString()", "parseInt()", "Easy"),
    ("Which function converts a string to a floating-point number?", "parseInt()|parseFloat()|toFixed()|toString()", "parseFloat()", "Easy"),
    ("Which method formats a number with a fixed number of decimal places?", "toFixed()|toPrecisionOnly()|round()|formatNumber()", "toFixed()", "Medium"),

    ("Which built-in object provides mathematical functions?", "Math|Number|Array|Date", "Math", "Easy"),
    ("Which method returns a random number between 0 inclusive and 1 exclusive?", "Math.random()|Math.round()|Math.floor()|Math.randomInt()", "Math.random()", "Easy"),
    ("Which method rounds a number to the nearest integer?", "Math.floor()|Math.ceil()|Math.round()|Math.trunc()", "Math.round()", "Easy"),
    ("Which method rounds a number down?", "Math.ceil()|Math.floor()|Math.round()|Math.abs()", "Math.floor()", "Easy"),
    ("Which method rounds a number up?", "Math.floor()|Math.ceil()|Math.round()|Math.trunc()", "Math.ceil()", "Easy"),
    ("Which object is used to work with dates and times?", "Time|Clock|Date|Calendar", "Date", "Easy"),
    ("Which method returns the current timestamp in milliseconds?", "Date.now()|Date.current()|Date.time()|Date.getNow()", "Date.now()", "Medium"),
    ("Which keyword throws an exception?", "throw|raise|error|catch", "throw", "Medium"),
    ("Which block handles an exception?", "try...catch|if...else|for...while|switch...case", "try...catch", "Easy"),
    ("Which block executes after try/catch regardless of outcome?", "finally|else|default|last", "finally", "Medium")
]


def get_javascript_questions():
    questions = []

    for question, options, answer, difficulty in JAVASCRIPT_DATA:
        questions.append({
            "question": question,
            "options": options.split("|"),
            "answer": answer,
            "difficulty": difficulty
        })

    return questions


if __name__ == "__main__":
    print("JavaScript questions:", len(get_javascript_questions()))
