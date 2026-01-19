# GitHub MCP Server - Complete Setup Guide

## Prerequisites

You need Node.js installed. Follow these steps:

### 1. Install Node.js

**Download Node.js:**
- Go to: https://nodejs.org/
- Download the **LTS version** (Long Term Support)
- Run the installer
- ✅ Check "Automatically install necessary tools" during installation
- Restart your terminal/VS Code after installation

**Verify installation:**
```powershell
node --version
npm --version
```

### 2. Create GitHub Personal Access Token

1. Visit: https://github.com/settings/tokens
2. Click **"Generate new token"** → **"Generate new token (classic)"**
3. Name it: `VS Code MCP Server`
4. Select these scopes:
   - ✅ `repo` - Full control of repositories
   - ✅ `read:user` - Read user profile
5. Click **"Generate token"**
6. **COPY THE TOKEN** (you won't see it again!)

### 3. Install MCP Server Dependencies

Open PowerShell in VS Code terminal:

```powershell
cd C:\Users\gsubramani\Documents\Codebase\machine-learning-zoomcamp-homework\github-mcp-server
npm install
```

This will install:
- `@modelcontextprotocol/sdk` - MCP protocol implementation
- `@octokit/rest` - GitHub API client

### 4. Configure VS Code Settings

**Option A: Via VS Code UI**
1. Press `Ctrl+,` to open Settings
2. Click the **"Open Settings (JSON)"** icon (top right)
3. Add this configuration:

**Option B: Edit settings.json directly**

Location: `C:\Users\gsubramani\AppData\Roaming\Code\User\settings.json`

Add this block:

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
        "GITHUB_TOKEN": "ghp_YourActualTokenHere"
      }
    }
  }
}
```

**IMPORTANT:** Replace `ghp_YourActualTokenHere` with your actual GitHub token!

### 5. Restart VS Code

Close VS Code completely and reopen it.

### 6. Test the Setup

In GitHub Copilot Chat, try these commands:

```
List my GitHub repositories
```

```
Show me details about the machine-learning-zoomcamp-homework repository
```

```
List branches in Ganeshkumbara/machine-learning-zoomcamp-homework
```

## Verification Checklist

- [ ] Node.js installed (`node --version` works)
- [ ] npm installed (`npm --version` works)
- [ ] Dependencies installed (`node_modules/` folder exists)
- [ ] GitHub token created with `repo` and `read:user` scopes
- [ ] VS Code settings.json updated with correct path and token
- [ ] VS Code restarted
- [ ] Copilot Chat responds to GitHub commands

## Troubleshooting

### "npm is not recognized"
→ Node.js not installed or not in PATH. Reinstall Node.js and restart terminal.

### "Cannot find module '@modelcontextprotocol/sdk'"
→ Run `npm install` in the github-mcp-server directory.

### "Authentication failed" errors
→ Check your GitHub token:
```powershell
curl -H "Authorization: token YOUR_TOKEN" https://api.github.com/user
```

### MCP server not loading in VS Code
1. Open VS Code Developer Tools: `Help` → `Toggle Developer Tools`
2. Go to Console tab
3. Look for MCP-related errors
4. Common issues:
   - Path to index.js is wrong (use double backslashes `\\` in Windows paths)
   - GitHub token is invalid or expired
   - Node.js not in system PATH

### Check if MCP server is running
In VS Code Developer Console, look for:
```
GitHub MCP server running on stdio
```

## Security Best Practices

⚠️ **NEVER commit your GitHub token to git!**

- Keep tokens in VS Code settings.json only
- The `.gitignore` already excludes `.env` files
- Rotate tokens every 90 days
- Use minimal required permissions

## What You Can Do With This MCP Server

Once configured, I can:

✅ List your repositories
✅ Get repository details (stars, forks, languages)
✅ List branches
✅ Read file contents from repos
✅ Create issues
✅ And more with additional tools you can add!

## Next Steps After Setup

After everything works, you can extend the MCP server with more tools:
- Create pull requests
- List issues
- Manage GitHub Actions workflows
- Search code
- Manage releases

Just ask me and I'll help add more functionality!
