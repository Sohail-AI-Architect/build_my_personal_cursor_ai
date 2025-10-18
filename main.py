from agents import Runner, set_tracing_disabled, Agent
from my_config.my_gemini_agent import GEMINI_MODEL
from my_tool_function.func import file_and_folder_handler
import rich


# ✅ Disable tracing for cleaner console output
set_tracing_disabled(disabled=True)

# ✅ Define your File Handler Agent
file_handler_agent = Agent(
    name="FileHandlerAgent",
    instructions="""
You are a helpful file management assistant. You can:
1. Create folders and files
2. Write content to files
3. Read content from files
4. You should use the tool to perform file and folder operations
5. Generate HTML, CSS, and JS code snippets when required

Examples of what you can do:
- Create a folder named 'my_folder'
- Inside 'my_folder', create a file named e.g. 'index.html' and write a basic HTML boilerplate code in it
- Read the content of 'my_folder/index.html'
""",
    model=GEMINI_MODEL,
    tools=[file_and_folder_handler]
)

# ✅ Input text for your agent
input_text = """
Create a folder named "full_stack" with three files inside it:
1. index.html
2. style.css
3. script.js

index.html:
- Use HTML5 doctype and a basic page structure.
- Link to style.css and script.js (relative paths).
- Add <h1>Full Stack Project Setup</h1>.
- Add a <p> that says: "HTML, CSS, and JS are connected successfully."
- Add a button with id="clickMe" and text "Click Me".

style.css:
- Body: light background color, center content vertically and horizontally.
- h1: blue color, bold, some margin.
- Button: padding, rounded corners, pointer on hover, hover changes background slightly.

script.js:
- Listen for button with id "clickMe".
- On click, show an alert: "Full Stack Setup Working Successfully!".
"""

# ✅ Run synchronously and get results
results = Runner.run_sync(
    starting_agent=file_handler_agent,
    input=input_text,
)

# ✅ Print the final result
rich.print(results.final_output)
