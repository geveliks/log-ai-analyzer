

# AI Log Analyzer

AI-powered log analysis tool built with Python.

## Overview

AI Log Analyzer reads log files, counts severity levels, and uses a LLM to generate structured incident reports.

The project was built to demonstrate:
 -  Python development
 -  CLI application design
 -  Log parsing and analysis
 -  AI integration
 -  JSON report generation
 -  Software architecture and Git workflow

## Features
 -  Parse log files
 -  Count ERROR, WARNING, and INFO events
 -  Generate AI-powered incident analysis
 -  Structured JSON output
 -  Export reports to JSON files
 -  CLI

## Project Structure

log-ai-analyzer/  
├── analyzer.py  
├── parser.py  
├── stats.py  
├── ai/  
│   ├── analyzer_ai.py  
│   ├── client.py  
│   └── prompts.py  
└── sample.log  

## Installation

### Clone the repository:

git clone <repository-url>
cd log-ai-analyzer

### Install dependencies:

pip install requests

### Set your API key:

$env:OPENROUTER_API_KEY="YOUR_API_KEY"

## Usage

Analyze a log file:

python analyzer.py --file sample.log

Generate JSON output:

python analyzer.py --file sample.log --json

Export report:

python analyzer.py --file sample.log --output report.json

## Example JSON Output

``` json
{
   "stats": {
     "ERROR": 3,
     "WARNING": 1,
     "INFO": 2
   },
   "analysis": {
     "summary": "Network instability detected",
     "root_cause": "Interface failure",
     "impact": "Routing disruption",
     "severity": "HIGH",
     "recommendations": [
      "Check interface status",  
       "Review routing protocols"  
     ]  
   }  
 } 
  ```

## Future Improvements
-   FastAPI web interface
-   Incident categorization
-   Severity scoring engine
-   HTML reports
-   Automated testing with pytest
-   Docker support

## Technologies
-   Python
-   OpenRouter API
-   JSON
-   argparse
-   requests
-   Git

## Author

Dolgov Vladimir

Personal portfolio project focused on Python, AI integration, and DevOps-style log analysis.