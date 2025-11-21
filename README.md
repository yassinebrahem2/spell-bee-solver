# Spell Bee Solver

A smart assistant for solving Spelling Bee word puzzle games using browser automation.

## Features

-  Automated word testing with Playwright
-  Multiple dictionary sources (TWL06, SOWPODS, Enable1, Words Alpha)
-  Human-like typing simulation with random delays
-  Smart notification detection using CSS opacity tracking
-  Real-time progress tracking
-  Screenshot capture of results
-  Fully configurable via JSON
-  Easy setup with Makefile

## Quick Start

### 1. Setup

```bash
make setup
```

This will:
- Create a Python virtual environment
- Install all dependencies
- Download Playwright browsers

### 2. Configure

Edit `config.json` to match your local server URL:

```json
{
  "server": {
    "url": "http://localhost:3000"
  },
  "word_list": {
    "sources": ["community"]
  }
}
```

### 3. Run

```bash
make run
```

## Makefile Commands

| Command | Description |
|---------|-------------|
| `make setup` | Complete first-time setup |
| `make run` | Run the solver |
| `make clean` | Remove cache files and screenshots |
| `make clean-all` | Remove everything including venv and word lists |
| `make wordlists` | Show downloaded word lists |
| `make update` | Update dependencies |
| `make help` | Show all available commands |

## Word List Sources

Configure multiple dictionary sources in `config.json`:

```json
{
  "word_list": {
    "sources": ["community", "twl06", "sowpods"]
  }
}
```

### Available Sources

| Source | Words | Description |
|--------|-------|-------------|
| `community` | ~370k | Words Alpha - Best for Spelling Bee |
| `twl06` | ~180k | US Scrabble dictionary |
| `sowpods` | ~270k | International Scrabble dictionary |
| `enable1` | ~172k | Common word games dictionary |
| `words_alpha` | ~370k | Same as community |

**Recommended configurations:**

```jsonc
// Best coverage for Spelling Bee
{"sources": ["community"]}

// Maximum coverage (combines all dictionaries)
{"sources": ["community", "twl06", "sowpods", "enable1"]}

// Scrabble dictionaries only
{"sources": ["twl06", "sowpods"]}
```

Word lists are automatically downloaded on first run to the `wordlists/` directory.

## Configuration

### Server Settings

```json
{
  "server": {
    "url": "http://localhost:3000",
    "load_timeout": 5000
  }
}
```

### Timing Settings

```json
{
  "timing": {
    "pause_between_attempts": 0.2,
    "typing_speed": {
      "min_delay": 0.05,
      "max_delay": 0.15
    }
  }
}
```

- `pause_between_attempts`: Delay between word submissions (seconds)
- `typing_speed`: Random delay range between keystrokes (seconds)

### Word Length

```json
{
  "word_list": {
    "min_length": 4,
    "max_length": 11
  }
}
```

### Display Options

```json
{
  "output": {
    "show_browser": true,
    "print_progress_every": 100,
    "print_rejected": false
  }
}
```

- `show_browser`: Set to `false` for headless mode
- `print_progress_every`: Show progress every N words
- `print_rejected`: Show rejected words in output

## Project Structure

```text
spell-bee-solver/
├── main.py # Entry point
├── src/
│ └── spell_bee_solver/
│ ├── config_loader.py # Configuration handling
│ ├── word_list_manager.py # Word list management
│ ├── browser_controller.py # Browser automation
│ ├── notification_detector.py # Game response detection
│ └── typing_simulator.py # Human-like typing
├── wordlists/ # Auto-downloaded dictionaries
├── screenshots/ # Generated screenshots
├── config.json # Configuration file
├── requirements.txt # Python dependencies
├── Makefile # Build automation
└── README.md
```

## How It Works

1. **Letter Extraction**: Reads the honeycomb letters from the game HTML using CSS selectors
2. **Word Filtering**: Loads and combines multiple dictionaries, filters for valid candidates
3. **Human Simulation**: Types each word letter-by-letter with random delays (50-150ms)
4. **Response Detection**: Monitors notification elements' opacity/display CSS properties
5. **Result Tracking**: Counts accepted, rejected, and undetected words
6. **Screenshot**: Captures final results before closing

## Custom Word Additions

Create `wordlists/custom_additions.txt` to add words not in standard dictionaries:

```text
word1
word2
word3
```

These will be automatically loaded with your chosen dictionaries.

## Manual Installation (without Makefile)

If you prefer not to use the Makefile, run these commands:

```bash
# Create virtual environment
python -m venv venv

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium

# Run the solver
python main.py
```

To activate the virtual environment on Windows (PowerShell):

```powershell
venv\Scripts\Activate.ps1
```

To activate on macOS/Linux (bash):

```bash
source venv/bin/activate
```

## Troubleshooting

### Word lists not downloading

Manually download from:
- TWL06: http://www.wordgamedictionary.com/twl06/download/twl06.txt
- SOWPODS: http://www.wordgamedictionary.com/sowpods/download/sowpods.txt
- Enable1: https://github.com/dolph/dictionary/raw/master/enable1.txt

Save to the `wordlists/` directory.

### Browser not opening

Make sure Playwright browsers are installed:

```bash
playwright install chromium
```

### Selectors not working

Inspect your local game's HTML and update selectors in `config.json` to match your implementation.

## Requirements

- Python 3.8+
- Internet connection (for downloading word lists)
- Chromium browser (auto-installed by Playwright)

## License

MIT License - See LICENSE file for details

## Disclaimer

This tool is for educational purposes only. Use responsibly and in accordance with the terms of service of any game you're playing.
