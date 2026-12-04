
# html_questions.py

HTML_DATA = [
    ("What does HTML stand for?", "Hyper Text Markup Language|High Text Machine Language|Hyper Transfer Markup Language|Home Tool Markup Language", "Hyper Text Markup Language", "Easy"),
    ("Which tag defines the main HTML document?", "<html>|<head>|<body>|<main>", "<html>", "Easy"),
    ("Which tag contains metadata?", "<body>|<head>|<footer>|<section>", "<head>", "Easy"),
    ("Which tag contains visible page content?", "<head>|<body>|<title>|<meta>", "<body>", "Easy"),
    ("Which tag creates the largest heading?", "<h6>|<heading>|<h1>|<head>", "<h1>", "Easy"),
    ("Which tag creates a paragraph?", "<para>|<p>|<text>|<paragraph>", "<p>", "Easy"),
    ("Which tag inserts a line break?", "<break>|<lb>|<br>|<hr>", "<br>", "Easy"),
    ("Which tag creates a horizontal line?", "<line>|<hr>|<br>|<border>", "<hr>", "Easy"),
    ("Which tag creates a hyperlink?", "<link>|<a>|<href>|<url>", "<a>", "Easy"),
    ("Which attribute specifies a hyperlink destination?", "src|alt|href|target", "href", "Easy"),

    ("Which tag displays an image?", "<picture>|<image>|<img>|<src>", "<img>", "Easy"),
    ("Which attribute specifies an image location?", "href|src|alt|link", "src", "Easy"),
    ("Which attribute provides alternative text for an image?", "title|name|alt|text", "alt", "Easy"),
    ("Which tag creates an unordered list?", "<ol>|<ul>|<li>|<list>", "<ul>", "Easy"),
    ("Which tag creates an ordered list?", "<ul>|<ol>|<li>|<dl>", "<ol>", "Easy"),
    ("Which tag defines a list item?", "<item>|<li>|<ul>|<list>", "<li>", "Easy"),
    ("Which tag creates a table?", "<tab>|<table>|<tr>|<td>", "<table>", "Easy"),
    ("Which tag defines a table row?", "<td>|<th>|<tr>|<row>", "<tr>", "Easy"),
    ("Which tag defines a table header cell?", "<td>|<th>|<thead>|<tr>", "<th>", "Easy"),
    ("Which tag defines a table data cell?", "<td>|<tr>|<th>|<tbody>", "<td>", "Easy"),

    ("Which tag defines the document title?", "<head>|<title>|<h1>|<name>", "<title>", "Easy"),
    ("Which tag links an external CSS file?", "<style>|<css>|<link>|<script>", "<link>", "Easy"),
    ("Which attribute identifies a unique element?", "class|style|id|name", "id", "Easy"),
    ("Which attribute can be shared by multiple elements?", "id|class|unique|key", "class", "Easy"),
    ("Which tag is used for inline styling?", "<css>|<style>|<design>|<inline>", "<style>", "Easy"),
    ("Which attribute applies inline CSS?", "class|css|style|design", "style", "Easy"),
    ("Which tag is used to include JavaScript?", "<javascript>|<js>|<script>|<code>", "<script>", "Easy"),
    ("Which declaration specifies HTML5?", "<!DOCTYPE html>|<DOCTYPE>|<HTML5>|<!HTML>", "<!DOCTYPE html>", "Easy"),
    ("HTML is primarily a ____.", "Programming language|Markup language|Database|Operating system", "Markup language", "Easy"),
    ("Which tag is used for bold importance?", "<b>|<strong>|<bold>|<important>", "<strong>", "Easy"),

    ("Which tag gives emphasized text?", "<i>|<em>|<mark>|<small>", "<em>", "Easy"),
    ("Which tag highlights text?", "<highlight>|<mark>|<strong>|<em>", "<mark>", "Easy"),
    ("Which tag displays smaller text?", "<small>|<tiny>|<sub>|<mini>", "<small>", "Easy"),
    ("Which tag displays subscript text?", "<sup>|<sub>|<small>|<down>", "<sub>", "Easy"),
    ("Which tag displays superscript text?", "<sub>|<sup>|<top>|<small>", "<sup>", "Easy"),
    ("Which tag represents deleted text?", "<del>|<remove>|<strike>|<delete>", "<del>", "Easy"),
    ("Which tag represents inserted text?", "<ins>|<add>|<new>|<insert>", "<ins>", "Easy"),
    ("Which tag displays preformatted text?", "<code>|<pre>|<format>|<text>", "<pre>", "Easy"),
    ("Which tag represents computer code?", "<code>|<program>|<pre>|<script>", "<code>", "Easy"),
    ("Which tag creates a quotation block?", "<quote>|<q>|<blockquote>|<cite>", "<blockquote>", "Medium"),

    ("Which tag creates a dropdown list?", "<select>|<option>|<dropdown>|<list>", "<select>", "Easy"),
    ("Which tag defines an option in a dropdown?", "<select>|<option>|<input>|<choice>", "<option>", "Easy"),
    ("Which tag creates a form?", "<input>|<form>|<fieldset>|<label>", "<form>", "Easy"),
    ("Which tag creates a text input field?", "<text>|<input>|<textbox>|<field>", "<input>", "Easy"),
    ("Which input type hides entered characters?", "text|password|hidden|email", "password", "Easy"),
    ("Which input type is used for email addresses?", "text|mail|email|address", "email", "Easy"),
    ("Which input type creates a radio button?", "radio|checkbox|button|select", "radio", "Easy"),
    ("Which input type allows multiple selections?", "radio|checkbox|text|submit", "checkbox", "Easy"),
    ("Which input type submits a form?", "button|submit|send|reset", "submit", "Easy"),
    ("Which input type clears a form to its initial values?", "clear|reset|delete|remove", "reset", "Easy"),

    ("Which attribute makes a field mandatory?", "required|must|validate|needed", "required", "Easy"),
    ("Which attribute specifies the maximum input length?", "maxlength|max|length|maxsize", "maxlength", "Medium"),
    ("Which attribute specifies a minimum numeric value?", "min|minimum|low|start", "min", "Easy"),
    ("Which attribute specifies a maximum numeric value?", "max|maximum|high|end", "max", "Easy"),
    ("Which attribute displays hint text inside an input?", "value|placeholder|hint|title", "placeholder", "Easy"),
    ("Which attribute connects a label to an input using its ID?", "for|id|name|target", "for", "Medium"),
    ("Which tag groups related form controls?", "<group>|<fieldset>|<section>|<formgroup>", "<fieldset>", "Medium"),
    ("Which tag provides a caption for a fieldset?", "<legend>|<caption>|<label>|<title>", "<legend>", "Medium"),
    ("Which form attribute specifies where data is sent?", "action|method|target|source", "action", "Medium"),
    ("Which form method usually sends data in the request body?", "GET|POST|LINK|SEND", "POST", "Medium"),

    ("Which element embeds audio?", "<sound>|<audio>|<music>|<media>", "<audio>", "Easy"),
    ("Which element embeds video?", "<movie>|<media>|<video>|<play>", "<video>", "Easy"),
    ("Which attribute shows media controls?", "buttons|controls|media|display", "controls", "Easy"),
    ("Which tag provides alternative media sources?", "<source>|<src>|<media>|<track>", "<source>", "Medium"),
    ("Which tag embeds another webpage?", "<frame>|<iframe>|<web>|<embedpage>", "<iframe>", "Easy"),
    ("Which tag draws graphics using JavaScript?", "<svg>|<canvas>|<draw>|<graphic>", "<canvas>", "Medium"),
    ("Which HTML element supports vector graphics?", "<canvas>|<svg>|<img>|<vector>", "<svg>", "Medium"),
    ("Which tag defines a figure caption?", "<caption>|<figcaption>|<figuretitle>|<label>", "<figcaption>", "Medium"),
    ("Which tag groups an image and its caption?", "<picture>|<figure>|<section>|<image>", "<figure>", "Easy"),
    ("Which tag adds subtitles or captions to video?", "<caption>|<track>|<subtitle>|<source>", "<track>", "Medium"),

    ("Which semantic tag defines navigation links?", "<nav>|<menu>|<links>|<navigation>", "<nav>", "Easy"),
    ("Which semantic tag defines the footer?", "<bottom>|<footer>|<end>|<foot>", "<footer>", "Easy"),
    ("Which semantic tag defines the header?", "<top>|<head>|<header>|<heading>", "<header>", "Easy"),
    ("Which tag represents independent content?", "<section>|<article>|<div>|<span>", "<article>", "Medium"),
    ("Which tag groups related content?", "<section>|<span>|<br>|<label>", "<section>", "Easy"),
    ("Which element represents the main content of a page?", "<body>|<main>|<content>|<article>", "<main>", "Easy"),
    ("Which element represents supplementary content?", "<aside>|<nav>|<main>|<header>", "<aside>", "Medium"),
    ("Which tag marks a date or time?", "<date>|<time>|<datetime>|<clock>", "<time>", "Medium"),
    ("Which element provides contact information?", "<address>|<contact>|<info>|<details>", "<address>", "Medium"),
    ("Which element creates expandable details?", "<details>|<summary>|<expand>|<more>", "<details>", "Medium"),

    ("Which tag defines the summary for a details element?", "<details>|<summary>|<caption>|<title>", "<summary>", "Medium"),
    ("Which attribute opens a link in a new tab or window?", "new|blank|target|window", "target", "Easy"),
    ("What is the value of target for a new tab?", "_new|_blank|_tab|newtab", "_blank", "Easy"),
    ("Which attribute opens a link in the same browsing context?", "_self|_blank|_parent|_top", "_self", "Medium"),
    ("Which attribute specifies an element's unique identifier?", "class|id|name|style", "id", "Easy"),
    ("Which tag creates a generic block container?", "<span>|<div>|<section>|<block>", "<div>", "Easy"),
    ("Which tag creates a generic inline container?", "<div>|<span>|<inline>|<text>", "<span>", "Easy"),
    ("Which tag defines a description list?", "<ul>|<ol>|<dl>|<list>", "<dl>", "Medium"),
    ("Which tag defines a term in a description list?", "<dd>|<dt>|<dl>|<li>", "<dt>", "Medium"),
    ("Which tag defines a description in a description list?", "<dt>|<dd>|<dl>|<li>", "<dd>", "Medium"),

    ("Which element defines a clickable button?", "<button>|<click>|<inputbutton>|<press>", "<button>", "Easy"),
    ("Which attribute disables an HTML form control?", "readonly|disabled|hidden|inactive", "disabled", "Easy"),
    ("Which attribute makes an input read-only?", "disabled|readonly|locked|fixed", "readonly", "Easy"),
    ("Which attribute specifies an element's language?", "lang|language|locale|code", "lang", "Medium"),
    ("Which attribute sets a tooltip for an element?", "alt|title|hint|tooltip", "title", "Easy"),
    ("Which tag defines metadata about an HTML document?", "<meta>|<data>|<info>|<head>", "<meta>", "Easy"),
    ("Which meta attribute helps define character encoding?", "charset|encoding|code|type", "charset", "Medium"),
    ("Which character encoding is commonly used for modern HTML pages?", "ASCII|UTF-8|UTF-16 only|ANSI", "UTF-8", "Easy"),
    ("Which meta setting helps make a page responsive on mobile devices?", "viewport|responsive|mobile|screen", "viewport", "Medium"),
    ("Which attribute loads an image only when needed near the viewport?", "async|defer|loading|lazyload", "loading", "Medium"),

    ("Which value enables native lazy loading for an image?", "lazy|slow|defer|auto", "lazy", "Medium"),
    ("What does the required attribute do in a form?", "Makes a field mandatory|Hides a field|Disables a field|Deletes a field", "Makes a field mandatory", "Easy"),
    ("Which API can store data in a browser across sessions?", "localStorage|sessionOnly|cookieStoreOnly|memory", "localStorage", "Medium"),
    ("Which HTML element can contain a page's navigation links?", "<nav>|<footer>|<aside>|<main>", "<nav>", "Easy"),
    ("Which attribute is used to associate an input with a datalist?", "list|options|select|data", "list", "Hard"),
    ("Which tag provides predefined options for an input?", "<options>|<datalist>|<selectlist>|<choices>", "<datalist>", "Medium"),
    ("Which element represents progress of a task?", "<meter>|<progress>|<status>|<range>", "<progress>", "Medium"),
    ("Which element represents a scalar measurement within a known range?", "<progress>|<meter>|<range>|<measure>", "<meter>", "Medium"),
    ("What does the contenteditable attribute do?", "Makes content editable|Deletes content|Hides content|Encrypts content", "Makes content editable", "Medium"),
    ("Which attribute can be used to provide custom data to an element?", "custom|data-*|value|metadata", "data-*", "Hard")
]


def get_html_questions():
    questions = []

    for question, options, answer, difficulty in HTML_DATA:
        questions.append({
            "question": question,
            "options": options.split("|"),
            "answer": answer,
            "difficulty": difficulty
        })

    return questions


if __name__ == "__main__":
    print("HTML questions:", len(get_html_questions()))
