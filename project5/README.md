# CS5740 Project: Coding Ducky with AI - Student Assignment

## Overview
The goal of this project is to use AI tools like Cline to explore how LLMs can be used both to code applications and within applications. You will be implementing a "Coding" page for "Ducky", the coding assistant, focusing on AI-powered code development features.

## Deliverables
1. A published Docker image following the format: `container.cs.vt.edu/studentname/cs5740-project-coding`
2. **REQUIRED**: Invite `quanzhif@vt.edu` and `mughees@vt.edu` as developers/collaborators on your repository
3. **SUBMIT**: Your container image name to Canvas before the grace period ends

## Getting Started

### Step 1: Fork and Clone
Fork the provided starting repository and clone it to your computer. **YOU MUST** invite `quanzhif@vt.edu` and `mughees@vt.edu` as Developer roles to your GitLab repository.

### Step 2: Development Environment
Load the project in VS Code or PyCharm. We recommend using Cline as your AI assistant for this project. Your IDE acts as a file editor while Python execution happens in the Docker container.
Follow the instructions in `SETUP.md` to set up your environment (.env) before you attempt to run the application locally.

### Step 3: Docker Setup
Build and run your Docker container:
```bash
docker build -t cs5740-project-coding .
docker run -p 8501:8501 -v .:/app cs5740-project-coding
```

### Step 4: Application Access
The Streamlit application will be available at: http://localhost:8501

## Your Assignment: Two Major Implementation Tasks

### Task 1: Implement Prompt Functions (20% of grade)

You must implement three critical prompt functions in `services/prompts.py`:

1. **`review_prompt(existing_code: str)`** - Generate prompts for code review
2. **`debug_prompt(debug_error_string: str, existing_code: str)`** - Generate prompts for debugging
3. **`modify_code_prompt(user_prompt: str, existing_code: str)`** - Generate prompts for code modification

**CRITICAL REQUIREMENTS:**
- You **MUST** use the provided helper functions:
  - `_code_analysis_safeguards()` for security and sentiment analysis
  - `_json_output_instructions()` for proper response formatting
- These functions enforce the same security measures and output format as the reference implementation
- Your prompts must work with the existing LLM system and JSON response parser

### Task 2: Build the Complete AI Code Assistant Interface (40% of grade)

You must implement the entire Streamlit interface in `pages/4_🤖_AI_Code_Assistant.py` with the following features:

#### Required Features:
1. **Code Review Functionality**
   - Allow users to submit code for review
   - Display comprehensive review feedback
   - Use your implemented `review_prompt()` function

2. **Code Debugging Functionality**
   - Accept code and error message input
   - Provide debugging suggestions and fixes
   - Use your implemented `debug_prompt()` function

3. **Code Modification Functionality**
   - Accept natural language modification requests
   - Support conversational, iterative improvements
   - Use your implemented `modify_code_prompt()` function

4. **Reset Functionality**
   - Clear all content, code, and conversation history
   - Allow users to start completely fresh

#### Technical Requirements:
- **Monaco Editor Integration**: Use `streamlit_monaco` for syntax-highlighted code editing
- **Streaming Responses**: Implement real-time LLM response streaming using `chat_handler.run_conversation()`
- **JSON Response Processing**: Use `services.extract` module to parse LLM responses
- **State Management**: Implement proper Streamlit session state management
- **Professional UI**: Create an intuitive, responsive user interface

#### Resources Available:
- `chat_handler.run_conversation()` for LLM streaming
- `services.extract.extract_json_response()` for parsing responses
- `services.extract.format_code_explanation()` for response formatting
- `streamlit_monaco` for code editor (already in dependencies)

## Implementation Approach

### You Are Expected to Use AI Tools
This assignment is designed for you to leverage AI assistants (like Cline) to help implement the features. The challenge is in:
- Understanding the system architecture
- Designing the user interface
- Integrating the components correctly
- Managing application state effectively

### Reference Video
A reference video will be provided showing all required features in action. Use this to understand the expected functionality and user experience.

## Submission Process

### Step 1: Build Your Image
```bash
docker build -t cs5740-project-coding .
```

### Step 2: Tag for Registry
```bash
docker tag cs5740-project-coding container.cs.vt.edu/studentname/cs5740-project-coding
```
*Replace `studentname` with your actual student name*

### Step 3: Push to Registry
```bash
docker push container.cs.vt.edu/studentname/cs5740-project-coding
```

### Step 4: Verify Your Submission
```bash
docker pull container.cs.vt.edu/studentname/cs5740-project-coding
docker run -p 8501:8501 -v .:/app container.cs.vt.edu/studentname/cs5740-project-coding
```

### Step 5: Submit to Canvas
**CRITICAL**: Submit your image name `container.cs.vt.edu/studentname/cs5740-project-coding` to Canvas before the deadline.

## Grading Criteria
- **60% - AI Code Assistant Features**: All four required features working properly
- **30% - Application Functionality**: Docker container runs and application loads
- **10% - Submission Format**: Correct image naming and Canvas submission

## Important Notes
- You can add Python modules to `pyproject.toml` as needed
- The `services/extract.py` module is provided to handle JSON parsing
- Focus on understanding how the components integrate together
- Use the reference video to guide your implementation
- Ask questions on Piazza for clarifications

## Success Tips
1. **Start with the prompts** - Get the three prompt functions working first
2. **Build incrementally** - Implement one feature at a time
3. **Test frequently** - Use the Docker container to test your changes
4. **Study the existing code** - Look at other pages for Streamlit patterns
5. **Use AI effectively** - Let AI tools help with implementation while you focus on architecture

Good luck with your implementation!
