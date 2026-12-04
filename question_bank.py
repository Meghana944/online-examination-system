
from python_questions import get_python_questions
from html_questions import get_html_questions
from css_questions import get_css_questions
from javascript_questions import get_javascript_questions
from java_questions import get_java_questions
from reasoning_questions import get_reasoning_questions
from aptitude_questions import get_aptitude_questions

QUESTION_BANK = {
    "Python": get_python_questions(),
    "HTML": get_html_questions(),
    "CSS": get_css_questions(),
    "JavaScript": get_javascript_questions(),
    "Java": get_java_questions(),
    "Logical & Reasoning": get_reasoning_questions(),
    "Aptitude": get_aptitude_questions()
}
