#!/usr/bin/env node
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { Octokit } from '@octokit/rest';

// Initialize GitHub client
const octokit = new Octokit({
  auth: process.env.GITHUB_TOKEN
});

// Create MCP server
const server = new Server(
  {
    name: 'github-mcp-server',
    version: '1.0.0',
  },
  {
    capabilities: {
      tools: {},
    },
  }
);

// Tool: List repositories
server.setRequestHandler('tools/list', async () => {
  return {
    tools: [
      {
        name: 'list_repos',
        description: 'List all repositories for the authenticated user',
        inputSchema: {
          type: 'object',
          properties: {
            visibility: {
              type: 'string',
              description: 'Filter by visibility: all, public, or private',
              enum: ['all', 'public', 'private'],
              default: 'all'
            },
            sort: {
              type: 'string',
              description: 'Sort by: created, updated, pushed, full_name',
              enum: ['created', 'updated', 'pushed', 'full_name'],
              default: 'updated'
            }
          }
        }
      },
      {
        name: 'get_repo',
        description: 'Get details about a specific repository',
        inputSchema: {
          type: 'object',
          properties: {
            owner: {
              type: 'string',
              description: 'Repository owner username'
            },
            repo: {
              type: 'string',
              description: 'Repository name'
            }
          },
          required: ['owner', 'repo']
        }
      },
      {
        name: 'list_branches',
        description: 'List branches in a repository',
        inputSchema: {
          type: 'object',
          properties: {
            owner: {
              type: 'string',
              description: 'Repository owner username'
            },
            repo: {
              type: 'string',
              description: 'Repository name'
            }
          },
          required: ['owner', 'repo']
        }
      },
      {
        name: 'get_file_content',
        description: 'Get content of a file from repository',
        inputSchema: {
          type: 'object',
          properties: {
            owner: {
              type: 'string',
              description: 'Repository owner username'
            },
            repo: {
              type: 'string',
              description: 'Repository name'
            },
            path: {
              type: 'string',
              description: 'Path to the file'
            },
            ref: {
              type: 'string',
              description: 'Branch, tag, or commit SHA (optional)'
            }
          },
          required: ['owner', 'repo', 'path']
        }
      },
      {
        name: 'create_issue',
        description: 'Create a new issue in a repository',
        inputSchema: {
          type: 'object',
          properties: {
            owner: {
              type: 'string',
              description: 'Repository owner username'
            },
            repo: {
              type: 'string',
              description: 'Repository name'
            },
            title: {
              type: 'string',
              description: 'Issue title'
            },
            body: {
              type: 'string',
              description: 'Issue body/description'
            }
          },
          required: ['owner', 'repo', 'title']
        }
      }
    ]
  };
});

// Tool execution handler
server.setRequestHandler('tools/call', async (request) => {
  const { name, arguments: args } = request.params;

  try {
    switch (name) {
      case 'list_repos': {
        const { data } = await octokit.repos.listForAuthenticatedUser({
          visibility: args.visibility || 'all',
          sort: args.sort || 'updated',
          per_page: 100
        });
        
        const repos = data.map(repo => ({
          name: repo.name,
          full_name: repo.full_name,
          description: repo.description,
          url: repo.html_url,
          private: repo.private,
          stars: repo.stargazers_count,
          language: repo.language,
          updated_at: repo.updated_at
        }));

        return {
          content: [
            {
              type: 'text',
              text: JSON.stringify(repos, null, 2)
            }
          ]
        };
      }

      case 'get_repo': {
        const { data } = await octokit.repos.get({
          owner: args.owner,
          repo: args.repo
        });

        return {
          content: [
            {
              type: 'text',
              text: JSON.stringify({
                name: data.name,
                full_name: data.full_name,
                description: data.description,
                url: data.html_url,
                private: data.private,
                stars: data.stargazers_count,
                forks: data.forks_count,
                language: data.language,
                default_branch: data.default_branch,
                created_at: data.created_at,
                updated_at: data.updated_at
              }, null, 2)
            }
          ]
        };
      }

      case 'list_branches': {
        const { data } = await octokit.repos.listBranches({
          owner: args.owner,
          repo: args.repo,
          per_page: 100
        });

        const branches = data.map(branch => ({
          name: branch.name,
          sha: branch.commit.sha,
          protected: branch.protected
        }));

        return {
          content: [
            {
              type: 'text',
              text: JSON.stringify(branches, null, 2)
            }
          ]
        };
      }

      case 'get_file_content': {
        const { data } = await octokit.repos.getContent({
          owner: args.owner,
          repo: args.repo,
          path: args.path,
          ref: args.ref
        });

        if (Array.isArray(data)) {
          return {
            content: [
              {
                type: 'text',
                text: 'Path is a directory. Files: ' + data.map(f => f.name).join(', ')
              }
            ]
          };
        }

        const content = Buffer.from(data.content, 'base64').toString('utf-8');

        return {
          content: [
            {
              type: 'text',
              text: content
            }
          ]
        };
      }

      case 'create_issue': {
        const { data } = await octokit.issues.create({
          owner: args.owner,
          repo: args.repo,
          title: args.title,
          body: args.body || ''
        });

        return {
          content: [
            {
              type: 'text',
              text: JSON.stringify({
                number: data.number,
                title: data.title,
                url: data.html_url,
                state: data.state
              }, null, 2)
            }
          ]
        };
      }

      default:
        throw new Error(`Unknown tool: ${name}`);
    }
  } catch (error) {
    return {
      content: [
        {
          type: 'text',
          text: `Error: ${error.message}`
        }
      ],
      isError: true
    };
  }
});

// Start server
async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error('GitHub MCP server running on stdio');
}

main().catch((error) => {
  console.error('Server error:', error);
  process.exit(1);
});
