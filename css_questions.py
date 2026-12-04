
# css_questions.py

CSS_DATA = [
    ("What does CSS stand for?", "Cascading Style Sheets|Computer Style System|Creative Style Sheets|Colorful Style Sheets", "Cascading Style Sheets", "Easy"),
    ("Which language is used to style HTML pages?", "HTML|CSS|Python|Java", "CSS", "Easy"),
    ("Which tag is used for internal CSS?", "<css>|<style>|<script>|<design>", "<style>", "Easy"),
    ("Which HTML attribute is used for inline CSS?", "class|id|style|css", "style", "Easy"),
    ("Which HTML tag links an external CSS file?", "<script>|<style>|<link>|<css>", "<link>", "Easy"),
    ("Which property changes text color?", "background|font-color|color|text-style", "color", "Easy"),
    ("Which property changes the background color?", "color|background-color|bgcolor|background-style", "background-color", "Easy"),
    ("Which symbol selects a class in CSS?", "#|.|*|@", ".", "Easy"),
    ("Which symbol selects an ID in CSS?", ".|#|*|&", "#", "Easy"),
    ("Which selector selects all elements?", "*|#|.|all", "*", "Easy"),

    ("Which property changes the font size?", "font-style|font-size|text-size|size", "font-size", "Easy"),
    ("Which property changes the font family?", "font-family|font-type|font-name|text-family", "font-family", "Easy"),
    ("Which property makes text bold?", "font-weight|font-style|text-bold|bold", "font-weight", "Easy"),
    ("Which property aligns text horizontally?", "text-position|text-align|align|font-align", "text-align", "Easy"),
    ("Which value centers text?", "left|right|center|justify-left", "center", "Easy"),
    ("Which property adds space inside an element's border?", "margin|padding|spacing|gap", "padding", "Easy"),
    ("Which property adds space outside an element's border?", "padding|margin|border-spacing|gap", "margin", "Easy"),
    ("Which property defines an element's border?", "outline|border|edge|box", "border", "Easy"),
    ("Which property rounds element corners?", "border-style|border-radius|corner|round", "border-radius", "Easy"),
    ("Which property adds a shadow around a box?", "text-shadow|box-shadow|border-shadow|element-shadow", "box-shadow", "Easy"),

    ("Which CSS property controls element width?", "size|width|length|horizontal", "width", "Easy"),
    ("Which CSS property controls element height?", "size|height|length|vertical", "height", "Easy"),
    ("Which unit is relative to the parent element's font size?", "px|em|cm|mm", "em", "Medium"),
    ("Which unit is relative to the root element's font size?", "em|rem|px|vh", "rem", "Medium"),
    ("Which unit represents a percentage of viewport width?", "vh|vw|px|em", "vw", "Medium"),
    ("Which unit represents a percentage of viewport height?", "vw|vh|rem|pt", "vh", "Medium"),
    ("Which property controls an element's transparency?", "visibility|opacity|display|transparent", "opacity", "Easy"),
    ("Which value makes an element fully transparent?", "0|1|50|100", "0", "Easy"),
    ("Which property sets the maximum width of an element?", "width|max-width|min-width|limit", "max-width", "Easy"),
    ("Which property sets the minimum height of an element?", "height|max-height|min-height|minimum", "min-height", "Easy"),

    ("Which property controls how an element is displayed?", "position|display|visibility|layout", "display", "Easy"),
    ("Which display value starts an element on a new line?", "inline|block|none|contents", "block", "Easy"),
    ("Which display value keeps an element in the same line?", "block|inline|none|grid", "inline", "Easy"),
    ("Which display value supports width and height while remaining inline?", "inline|inline-block|block|contents", "inline-block", "Medium"),
    ("Which display value hides an element and removes its layout space?", "hidden|visibility|none|display-none", "none", "Easy"),
    ("Which property hides an element but keeps its layout space?", "display:none|visibility:hidden|opacity:0 only|position:none", "visibility:hidden", "Medium"),
    ("Which property controls element positioning?", "display|position|float|align", "position", "Easy"),
    ("Which position value uses normal document flow?", "absolute|fixed|static|sticky", "static", "Easy"),
    ("Which position value positions relative to its normal location?", "relative|absolute|fixed|static", "relative", "Easy"),
    ("Which position value is positioned relative to the nearest positioned ancestor?", "static|relative|absolute|sticky", "absolute", "Medium"),

    ("Which position value stays fixed relative to the viewport?", "absolute|relative|fixed|static", "fixed", "Easy"),
    ("Which position value can stick during scrolling?", "sticky|static|absolute|relative", "sticky", "Easy"),
    ("Which property controls the stacking order of positioned elements?", "stack|z-index|layer|order", "z-index", "Easy"),
    ("Which property controls content that overflows an element?", "overflow|display|position|clip", "overflow", "Easy"),
    ("Which overflow value adds scrollbars when needed?", "hidden|visible|auto|clip", "auto", "Medium"),
    ("Which property controls floating elements?", "float|position|display|align", "float", "Easy"),
    ("Which property clears the effect of floating elements?", "clear|reset|float-clear|overflow", "clear", "Medium"),
    ("Which property specifies the mouse pointer appearance?", "mouse|cursor|pointer-style|hover", "cursor", "Easy"),
    ("Which value displays a hand pointer?", "default|pointer|text|move", "pointer", "Easy"),
    ("Which pseudo-class applies styles when the mouse is over an element?", ":focus|:hover|:active|:visited", ":hover", "Easy"),

    ("Which pseudo-class applies when an input receives focus?", ":hover|:focus|:visited|:checked", ":focus", "Easy"),
    ("Which pseudo-class selects the first child?", ":first|:first-child|:child-first|:start", ":first-child", "Easy"),
    ("Which pseudo-class selects the last child?", ":last-child|:last|:end|:last-element", ":last-child", "Easy"),
    ("Which pseudo-class selects an element based on its position among siblings?", ":nth-child()|:position()|:index()|:child-at()", ":nth-child()", "Medium"),
    ("Which pseudo-element inserts content before an element's content?", "::after|::before|:first|::start", "::before", "Medium"),
    ("Which pseudo-element inserts content after an element's content?", "::before|::after|::last|::end", "::after", "Medium"),
    ("Which pseudo-element styles the first letter?", "::first-letter|::first-word|::letter|:first", "::first-letter", "Medium"),
    ("Which pseudo-element styles the first line?", "::first-line|::line|::first-row|:line", "::first-line", "Medium"),
    ("Which selector selects elements with a specific attribute?", "[attribute]|#attribute|.attribute|*attribute", "[attribute]", "Medium"),
    ("Which combinator selects direct children?", "space|>|+|~", ">", "Medium"),

    ("Which combinator selects a direct adjacent sibling?", ">|+|~|space", "+", "Medium"),
    ("Which combinator selects all following siblings?", ">|+|~|#", "~", "Medium"),
    ("Which selector groups multiple selectors?", "Comma|Colon|Hash|Semicolon", "Comma", "Easy"),
    ("Which selector has the highest specificity among these?", "Element selector|Class selector|ID selector|Universal selector", "ID selector", "Medium"),
    ("Which keyword forces a declaration to take priority?", "!important|!priority|!force|!top", "!important", "Medium"),
    ("Which property sets the space between lines of text?", "letter-spacing|line-height|word-spacing|text-indent", "line-height", "Easy"),
    ("Which property controls spacing between letters?", "word-spacing|letter-spacing|line-height|text-align", "letter-spacing", "Easy"),
    ("Which property controls spacing between words?", "letter-spacing|word-spacing|line-height|text-indent", "word-spacing", "Easy"),
    ("Which property makes text italic?", "font-weight|font-style|text-decoration|font-variant", "font-style", "Easy"),
    ("Which property adds an underline to text?", "text-decoration|font-style|text-transform|text-align", "text-decoration", "Easy"),

    ("Which property changes text to uppercase or lowercase?", "text-transform|font-case|text-style|case", "text-transform", "Easy"),
    ("Which value makes text uppercase?", "capitalize|uppercase|lowercase|none", "uppercase", "Easy"),
    ("Which value capitalizes the first letter of each word?", "uppercase|capitalize|lowercase|title", "capitalize", "Easy"),
    ("Which property controls the background image?", "background-image|image|background-src|bg-image", "background-image", "Easy"),
    ("Which property controls background image repetition?", "background-repeat|repeat-image|image-repeat|background-loop", "background-repeat", "Medium"),
    ("Which value prevents a background image from repeating?", "repeat|no-repeat|none|stop", "no-repeat", "Easy"),
    ("Which property controls background image sizing?", "background-size|image-size|background-width|size", "background-size", "Easy"),
    ("Which value scales a background image to cover its container?", "contain|cover|fill|auto", "cover", "Medium"),
    ("Which property controls background image positioning?", "background-position|image-align|background-align|position", "background-position", "Easy"),
    ("Which value creates a linear color transition?", "linear-gradient()|color-change()|gradient()|transition()", "linear-gradient()", "Medium"),

    ("Which CSS layout model arranges items along one dimension?", "Grid|Flexbox|Float|Table", "Flexbox", "Easy"),
    ("Which property activates Flexbox?", "display:flex|position:flex|flex:true|layout:flex", "display:flex", "Easy"),
    ("Which property defines the main axis direction in Flexbox?", "align-items|flex-direction|justify-content|flex-wrap", "flex-direction", "Medium"),
    ("Which property aligns items along the main axis?", "align-items|justify-content|align-content|flex-align", "justify-content", "Medium"),
    ("Which property aligns items along the cross axis?", "justify-content|align-items|flex-direction|order", "align-items", "Medium"),
    ("Which value allows flex items to move onto multiple lines?", "nowrap|wrap|inline|multiple", "wrap", "Easy"),
    ("Which property changes the order of a flex item?", "order|flex-direction|position|align", "order", "Medium"),
    ("Which property defines the ability of a flex item to grow?", "flex-grow|flex-shrink|flex-basis|grow", "flex-grow", "Medium"),
    ("Which CSS layout system works in rows and columns?", "Flexbox|Grid|Float|Inline", "Grid", "Easy"),
    ("Which property activates CSS Grid?", "display:grid|position:grid|grid:true|layout:grid", "display:grid", "Easy"),

    ("Which property defines grid columns?", "grid-template-columns|grid-column|grid-layout|columns", "grid-template-columns", "Medium"),
    ("Which property defines grid rows?", "grid-template-rows|grid-row|grid-layout|rows", "grid-template-rows", "Medium"),
    ("Which unit represents a fraction of available grid space?", "px|fr|em|vh", "fr", "Medium"),
    ("Which property creates spacing between grid tracks?", "gap|margin|padding|spacing", "gap", "Easy"),
    ("Which property aligns grid items horizontally within their cells?", "align-items|justify-items|grid-flow|place-content", "justify-items", "Hard"),
    ("Which property controls how grid items are automatically placed?", "grid-auto-flow|grid-direction|grid-place|grid-order", "grid-auto-flow", "Hard"),
    ("Which at-rule is used for responsive styles?", "@media|@screen|@responsive|@device", "@media", "Easy"),
    ("Which feature detects viewport width in a media query?", "max-width|min-width|Both max-width and min-width|Neither", "Both max-width and min-width", "Medium"),
    ("What does responsive web design mean?", "Adapting layouts to different screen sizes|Using only images|Using only desktop styles|Disabling CSS", "Adapting layouts to different screen sizes", "Easy"),
    ("Which CSS function can help create flexible sizes based on a range?", "clamp()|range()|flexible()|scale()", "clamp()", "Hard"),

    ("Which property controls transitions between CSS values?", "transform|transition|animation|change", "transition", "Easy"),
    ("Which property specifies transition duration?", "transition-time|transition-duration|duration|animation-time", "transition-duration", "Easy"),
    ("Which property rotates, scales or moves an element?", "transition|transform|position|display", "transform", "Easy"),
    ("Which transform function rotates an element?", "scale()|rotate()|translate()|skew()", "rotate()", "Easy"),
    ("Which transform function changes an element's size?", "rotate()|scale()|translate()|skew()", "scale()", "Easy"),
    ("Which transform function moves an element?", "translate()|rotate()|scale()|skew()", "translate()", "Easy"),
    ("Which at-rule defines CSS animation steps?", "@keyframes|@animation|@frames|@motion", "@keyframes", "Medium"),
    ("Which property specifies the animation name?", "animation-name|animation-id|keyframe-name|motion-name", "animation-name", "Easy"),
    ("Which property specifies how long an animation takes?", "animation-duration|animation-speed|animation-time|animation-delay", "animation-duration", "Easy"),
    ("Which property delays the start of an animation?", "animation-wait|animation-delay|animation-start|animation-pause", "animation-delay", "Easy"),

    ("Which property controls the number of times an animation repeats?", "animation-count|animation-iteration-count|animation-repeat|animation-loop", "animation-iteration-count", "Medium"),
    ("Which value repeats an animation forever?", "infinite|always|repeat|continuous", "infinite", "Easy"),
    ("Which property controls how content fits inside an image box?", "object-fit|image-fit|background-size|fit-content", "object-fit", "Medium"),
    ("Which object-fit value preserves the whole image inside its box?", "cover|contain|fill|none", "contain", "Medium"),
    ("Which property controls the crop position of replaced content?", "object-position|image-position|background-position|content-position", "object-position", "Hard"),
    ("Which property defines the aspect ratio of an element?", "ratio|aspect-ratio|element-ratio|box-ratio", "aspect-ratio", "Medium"),
    ("Which property clips an element to a specified shape?", "clip-path|overflow|mask-only|shape", "clip-path", "Hard"),
    ("Which function creates a circular clipping shape?", "circle()|round()|ellipse-only()|shape()", "circle()", "Medium"),
    ("Which property controls whether an element can be resized?", "resize|scale|transform|overflow", "resize", "Medium"),
    ("Which CSS feature allows custom properties beginning with two hyphens?", "CSS variables|CSS constants|CSS functions|CSS selectors", "CSS variables", "Medium"),

    ("Which CSS function retrieves a custom property?", "get()|var()|value()|custom()", "var()", "Medium"),
    ("Which selector targets the root element?", ":root|:main|:html|:document", ":root", "Medium"),
    ("Which property defines the box model sizing calculation?", "box-sizing|box-model|size-mode|display", "box-sizing", "Easy"),
    ("Which box-sizing value includes padding and border within declared width?", "content-box|border-box|padding-box|margin-box", "border-box", "Medium"),
    ("Which property adds space between flex or grid items?", "gap|margin-only|padding-only|border-spacing", "gap", "Easy"),
    ("Which property prevents an element from shrinking below its minimum size in Flexbox?", "flex-shrink|flex-grow|min-width|flex-basis", "min-width", "Hard"),
    ("Which CSS property controls whether text can be selected?", "user-select|text-select|selection|selectable", "user-select", "Medium"),
    ("Which pseudo-class selects a checked checkbox?", ":selected|:checked|:active|:focus", ":checked", "Easy"),
    ("Which property controls the visibility of the back face of a transformed element?", "backface-visibility|visibility|transform-style|display", "backface-visibility", "Hard"),
    ("Which property controls whether nested 3D elements preserve their 3D position?", "transform-style|perspective|transform-origin|backface-visibility", "transform-style", "Hard")
]


def get_css_questions():
    questions = []

    for question, options, answer, difficulty in CSS_DATA:
        questions.append({
            "question": question,
            "options": options.split("|"),
            "answer": answer,
            "difficulty": difficulty
        })

    return questions


if __name__ == "__main__":
    print("CSS questions:", len(get_css_questions()))
