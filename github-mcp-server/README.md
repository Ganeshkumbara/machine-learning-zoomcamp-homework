# GitHub MCP Server

A Model Context Protocol (MCP) server that provides GitHub API integration for VS Code Copilot.

## Features

- **list_repos**: List all repositories for authenticated user
- **get_repo**: Get details about a specific repository
- **list_branches**: List branches in a repository
- **get_file_content**: Get content of files from repository
- **create_issue**: Create issues in repositories

## Setup Instructions

### Step 1: Install Dependencies

```bash
cd github-mcp-server
npm install
```

### Step 2: Create GitHub Personal Access Token

1. Go to GitHub: https://github.com/settings/tokens
2. Click "Generate new token" → "Generate new token (classic)"
3. Give it a name like "VS Code MCP Server"
4. Select scopes:
   - ✅ `repo` (Full control of private repositories)
   - ✅ `read:user` (Read user profile data)
5. Click "Generate token"
6. **Copy the token** (you won't see it again!)

### Step 3: Configure VS Code Settings

**Windows:** `%APPDATA%\Code\User\settings.json`
**Mac/Linux:** `~/.config/Code/User/settings.json`

Add this configuration:

```json
{
  "github.copilot.chat.mcp.enabled": true,
  "github.copilot.chat.mcp.servers": {
    "github": {
      "command": "node",
      "args": [
        "C:\\Users\\gsubramani\\Documents\\Codebase\\machine-learning-zoomcamp-homework\\github-mcp-server\\index.js"
      ],
      "env": {
        "GITHUB_TOKEN": "YOUR_GITHUB_TOKEN_HERE"
      }
    }
  }
}
```

**Replace:**
- `YOUR_GITHUB_TOKEN_HERE` with your actual GitHub token
- Update the path to match your system

### Step 4: Restart VS Code

Close and reopen VS Code for the MCP server to be loaded.

## Usage Examples

Once configured, you can ask GitHub Copilot:

- "List my GitHub repositories"
- "Show me details about the machine-learning-zoomcamp-homework repo"
- "List branches in my Ganeshkumbara/machine-learning-zoomcamp-homework repository"
- "Get the content of README.md from my repo"
- "Create an issue in my repo titled 'Bug fix needed'"

## Security Notes

⚠️ **Important:**
- Never commit your GitHub token to git
- Add `.env` files to `.gitignore`
- Use tokens with minimal required permissions
- Rotate tokens regularly

## Troubleshooting

### MCP server not loading
1. Check VS Code Developer Console: `Help` → `Toggle Developer Tools`
2. Look for MCP-related errors
3. Verify the path to `index.js` is correct
4. Ensure Node.js is installed and in PATH

### Authentication errors
1. Verify your GitHub token is valid
2. Check token has required scopes
3. Test token with GitHub API directly:
   ```bash
   curl -H "Authorization: token YOUR_TOKEN" https://api.github.com/user
   ```

### Module not found errors
1. Ensure you ran `npm install` in the github-mcp-server directory
2. Check `node_modules` folder exists

## Development

To test the server standalone:

```bash
export GITHUB_TOKEN="your_token_here"
node index.js
```

Then send MCP protocol messages via stdin.

## Available Tools

### list_repos
Lists repositories for authenticated user.

**Parameters:**
- `visibility` (optional): "all", "public", or "private"
- `sort` (optional): "created", "updated", "pushed", "full_name"

### get_repo
Get details about a specific repository.

**Parameters:**
- `owner` (required): Repository owner
- `repo` (required): Repository name

### list_branches
List branches in a repository.

**Parameters:**
- `owner` (required): Repository owner
- `repo` (required): Repository name

### get_file_content
Get content of a file from repository.

**Parameters:**
- `owner` (required): Repository owner
- `repo` (required): Repository name
- `path` (required): File path
- `ref` (optional): Branch/tag/commit

### create_issue
Create a new issue in a repository.

**Parameters:**
- `owner` (required): Repository owner
- `repo` (required): Repository name
- `title` (required): Issue title
- `body` (optional): Issue description
