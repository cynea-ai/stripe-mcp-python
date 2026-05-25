# How to Get Your Stripe Test Key & Test the Server

## Step 1: Create a Free Stripe Account

1. Go to https://dashboard.stripe.com/register
2. Sign up with your email (no credit card needed)
3. You'll land on the Stripe Dashboard

## Step 2: Get Your Test API Key

1. In the dashboard, make sure "Test mode" toggle (top right) is ON
2. Go to https://dashboard.stripe.com/test/apikeys
3. You'll see "Secret key" — click "Reveal test key"
4. Copy the key (starts with sk_test_...)

⚠️ NEVER share this key publicly or commit it to Git!

## Step 3: Install & Run the Server

Open VS Code terminal in your stripe-mcp-python folder:

```bash
# Create virtual environment
python -m venv .venv

# Activate it (Windows)
.venv\Scripts\activate

# Install the project
pip install -e .

# Set your test key and run
set STRIPE_API_KEY=sk_test_YOUR_KEY_HERE
stripe-mcp --help
```

## Step 4: Test with MCP Inspector

The easiest way to test is with the MCP Inspector:

```bash
# Install Node.js first if you don't have it (https://nodejs.org)
npx @modelcontextprotocol/inspector stripe-mcp
```

This opens a web UI where you can:
- See all 41 tools listed
- Click any tool and test it
- See the JSON responses

## Step 5: Test with Claude Desktop

1. Open Claude Desktop settings
2. Go to "Developer" → "Edit Config"
3. Paste this (replace YOUR_KEY):

```json
{
  "mcpServers": {
    "stripe": {
      "command": "stripe-mcp",
      "env": {
        "STRIPE_API_KEY": "sk_test_YOUR_KEY_HERE"
      }
    }
  }
}
```

4. Restart Claude Desktop
5. You'll see a 🔌 icon — click it to see your Stripe tools
6. Try asking: "List my Stripe customers" or "Create a test customer with email test@example.com"

## Example Test Commands

Once connected, try these in Claude Desktop or the MCP Inspector:

- "List all my Stripe customers"
- "Create a customer named John Doe with email john@example.com"
- "Create a product called Premium Plan"
- "Create a price of $29.99/month for that product"
- "What's my current Stripe balance?"
- "List recent payment intents"
