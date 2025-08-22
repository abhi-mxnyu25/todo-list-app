# To-Do List App

A simple Python-based to-do list application with both command-line and GUI interfaces, featuring AI-powered task suggestions using Google's Gemini API.

## Features

- **Add Tasks**: Create new tasks with descriptions
- **View Tasks**: Display all tasks with completion status
- **Mark as Done**: Toggle task completion status
- **Delete Tasks**: Remove individual tasks
- **AI Suggestions**: Get AI-powered task recommendations (requires Gemini API key)
- **Dual Interface**: Both command-line and GUI versions available

## Technologies Used

- **Python 3.3.12.9**
- **Google Gemini API** (for AI features)
- **Tkinter** (for GUI interface)
- **python-dotenv** (for environment variables)

## Prerequisites

- Python 3.6 or higher
- pip (Python package installer)

## Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/abhi-mxnyu25/todo-list-app.git
   cd todo-list-app
   ```

2. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables** (optional, for AI features):
   - Copy `.env.example` to `.env`
   - Add your Google Gemini API key:
     ```
     GEMINI_API_KEY=your_api_key_here
     ```

## Usage

### Command Line Interface
Run the CLI version:
```bash
python todo_app.py
```

### GUI Interface
Run the GUI version:
```bash
python todo_gui.py
```

### Menu Options (CLI)
1. **Add Task** - Enter a new task description
2. **View Tasks** - Display all current tasks
3. **Mark Task as Done** - Toggle completion status
4. **Delete Task** - Remove a specific task
5. **AI Task Suggestions** - Get AI-powered recommendations (requires API key)
6. **Exit** - Close the application

## File Structure

```
todo-list-app/
├── todo_app.py          # Command-line interface
├── todo_gui.py          # GUI interface
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
├── .env                 # Your environment variables (create this)
└── README.md           # This file
```

## API Key Setup

To use AI features, obtain a Google Gemini API key:

1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Create a new API key
3. Add it to your `.env` file as shown above
4. Copy .env.example to a new file named .env.
5. In .env, replace GEMINI_API_KEY=your_api_key_here with your own Google Gemini API key.
6. Do not commit your .env; it should remain in your local setup only.



## Contributing

Feel free to fork this repository and submit pull requests for improvements.

## License

This project is open source and available under the [MIT License](LICENSE).

## Contact

- **Developer**: Abhimanyu Chauhan
- **Email**: abhimanyuch25@gmail.com
- **GitHub**: [@abhi-mxnyu25](https://github.com/abhi-mxnyu25)

## Future Enhancements

- [ ] Task categories and tags
- [ ] Due date functionality
- [ ] Data persistence (save to file)
- [ ] Task priority levels
- [ ] Export/import functionality