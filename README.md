# 🏋️ Workout Plan Generator

AI-powered personalized workout plan generator using Groq API and Shiny for Python.

## Features

- 🎯 Personalized workout plans based on fitness goals
- 💪 Multiple muscle group targeting
- 📊 Experience level customization
- ⏱️ Adjustable workout duration
- 🏋️ Equipment-specific exercises
- 📥 Download plans in Markdown format
- 📄 Export to PDF format
- 🎨 Beautiful pastel-themed UI

## Installation

1. Clone this repository or create from template:
```bash
shiny create --template workout-plan --mode core
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your environment variables:
```bash
cp .env.example .env
```

4. Add your Groq API key to `.env`:
```
GROQ_API_KEY=your_actual_api_key_here
```

## Usage

Run the application:
```bash
shiny run app-core.py
```

Or with a custom port:
```bash
PORT=8001 shiny run app-core.py
```

## Configuration Options

- **Muscle Group**: Choose target muscle group (chest, back, legs, etc.)
- **Goal**: Select training objective (hypertrophy, strength, endurance, definition)
- **Equipment**: Specify available gym equipment
- **Experience Level**: Set your training experience (1-10)
- **Duration**: Workout length in minutes (45-120)
- **Days per Week**: Training frequency (3-6 days)
- **Body Weight**: Your current weight for personalized recommendations
- **Injuries/Limitations**: Specify any physical limitations

## Technology Stack

- **Shiny for Python**: Interactive web framework
- **Groq API**: AI-powered workout generation using LLaMA 3.1
- **ReportLab**: PDF generation
- **Markdown2**: Markdown processing
- **Faicons**: Icon library

## License

MIT License

## Author

Created as a personalized AI fitness coaching application.
