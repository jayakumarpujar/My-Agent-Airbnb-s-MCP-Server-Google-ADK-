# Airbnb MCP ADK Agent

An AI-powered agent built with Google's Agent Development Kit (ADK) and Gemini 2.0 Flash, integrated with an Airbnb Model Context Protocol (MCP) server to enable autonomous interactions with Airbnb listings and services.

## Overview

This project demonstrates how to create an intelligent agent that can search and interact with Airbnb listings using standardized MCP protocols. The agent uses Google's ADK framework with Gemini 2.0 Flash for natural language processing and decision-making, while the MCP server provides a standardized interface to Airbnb's data services.

## Features

- **AI-Powered Search**: Natural language queries for Airbnb listings
- **MCP Integration**: Standardized protocol for tool interactions
- **Google ADK**: Leverages Gemini 2.0 Flash for intelligent responses
- **Autonomous Operation**: Agent can perform searches and provide recommendations
- **Extensible Architecture**: Easy to add more MCP servers or tools

## Architecture

The project consists of:

- `mcp_airbnb.py`: Main agent implementation using Google ADK
- `main.py`: Simple entry point (currently placeholder)
- MCP Server: External Airbnb MCP server (`@openbnb/mcp-server-airbnb`)
- Google ADK: Agent framework with Gemini 2.0 Flash model

## Prerequisites

- Python 3.12 or higher
- Node.js 20.x or higher (for MCP server)
- Google API Key for Gemini
- uv (Python package manager, optional but recommended)

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd Airbnb_mcp_adk
   ```

2. **Install Python dependencies:**
   ```bash
   cd mcp_airbnb
   uv sync  # or pip install -r requirements.txt
   ```

3. **Install Node.js dependencies:**
   The MCP server requires Node.js. If not installed:
   ```bash
   # On Ubuntu/Debian
   curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
   sudo apt-get install -y nodejs
   ```

4. **Set up environment variables:**
   Create a `.env` file in the `mcp_airbnb` directory:
   ```env
   GOOGLE_API_KEY=your_google_api_key_here
   ```

## Usage

### Running the Agent

From the `mcp_airbnb` directory:

```bash
python mcp_airbnb.py
```

The agent will:
1. Connect to the Airbnb MCP server
2. Load available tools
3. Process the predefined query
4. Return search results

### Custom Queries

Modify the `input_query` variable in `mcp_airbnb.py` to change the search query:

```python
input_query = "Find luxury apartments in New York for 3 nights"
```

### Using uv (Recommended)

```bash
uv run mcp_airbnb.py
```

## Configuration

### Google API Key

Obtain a Google API key from [Google AI Studio](https://makersuite.google.com/app/apikey) and set it in your `.env` file.

### MCP Server Options

The agent connects to `@openbnb/mcp-server-airbnb` with the following default options:
- Ignores robots.txt for broader access
- Runs via npx for easy execution

## Project Structure

```
Airbnb_mcp_adk/
├── LICENSE
├── README.md
└── mcp_airbnb/
    ├── main.py              # Simple entry point
    ├── mcp_airbnb.py        # Main agent implementation
    ├── pyproject.toml       # Python project configuration
    └── README.md            # Module-specific documentation
```

## Dependencies

### Python
- `google-adk`: Agent Development Kit
- `python-dotenv`: Environment variable management
- `httpx`: HTTP client
- `mcp`: Model Context Protocol library

### Node.js
- `@openbnb/mcp-server-airbnb`: Airbnb MCP server
- `npx`: Node.js package runner

## Development

### Adding New Tools

To extend the agent with additional MCP servers:

1. Import the new toolset
2. Add it to the agent's tools list
3. Update the instruction prompt

### Customizing the Agent

Modify the `LlmAgent` configuration in `get_agent_async()`:
- Change the model
- Update instructions
- Add more tools

## Troubleshooting

### Common Issues

1. **"No such file or directory: 'npx'"**
   - Install Node.js 20.x or higher

2. **"AttributeError: type object 'MCPToolset' has no attribute 'from_server'"**
   - Ensure you're using the correct ADK version
   - Check the code uses `McpToolset` instead of deprecated `MCPToolset`

3. **Timeout errors**
   - Check internet connection
   - Verify MCP server is accessible

4. **API key errors**
   - Ensure `GOOGLE_API_KEY` is set in `.env`
   - Verify the key has Gemini API access

### Logs

The agent provides detailed logging:
- MCP server connection status
- Tool loading information
- Search results and processing

## License

See LICENSE file for details.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Acknowledgments

- Google Agent Development Kit (ADK)
- Model Context Protocol (MCP)
- Airbnb MCP Server by @openbnb
- Gemini 2.0 Flash model
