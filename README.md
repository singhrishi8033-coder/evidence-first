# Evidence First

An offline security exercise for students. A reviewer studies three fictional records, takes an initial position, sees a fourth record, and revises the decision. The debrief links each explanation to specific evidence. A single set of cases powers both a standalone web demo and a local Model Context Protocol (MCP) server.

[Open the live demo](https://evidence-first-lab.jazzytapir1024.chatgpt.site)

## Quick demo

Open **Evidence-First.html** in a browser. No signup, network connection or API key is needed. Choose “The second city” and decide what could explain two distant sign-ins four minutes apart. Reveal E4, review the network record, then decide what can be concluded about the file activity. Use the tabs for the invoice and archive exercises. Reloading clears responses.

## MCP server

Tested with Python 3.12 and the MCP Python SDK 1.29.0. In the extracted project folder, create a virtual environment and install the pinned dependency.

```sh
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python test_session.py
```

On Windows replace `.venv/bin/python` with `.venv\Scripts\python.exe`. The server uses standard input and output. In a client that supports local MCP, point the command to the absolute path of the virtual environment’s Python executable and give it the absolute path to server.py as its only argument. Here is an example configuration. Replace both paths. If you already have other servers, add the evidence-first entry alongside them.

```json
{
  "mcpServers": {
    "evidence-first": {
      "command": "/absolute/path/to/evidence-first/.venv/bin/python",
      "args": ["/absolute/path/to/evidence-first/server.py"]
    }
  }
}
```

Suggested client prompt

> Start the archive exercise using Evidence First. Show me the three records and number the actions from 1 to 3. Wait for my choice before revealing E4. Wait again for my final decision. Then compare my answers with the teaching key, citing the evidence IDs.

| Tool | Inputs | Output |
|---|---|---|
| list_cases | None | Case IDs and titles |
| open_case | case_id | E1–E3 and first choices |
| reveal_record | case_id, first_choice | E4 and new choices |
| review_decisions | case_id, first_choice, final_choice | Selected actions, suggested actions and rationale |

The server is stateless. The client retains both 1-based answers. The server reads only the packaged fictional cases. It has no tool for accessing real logs or changing systems. The browser and server run independently. A connected AI client may send the exchange to its own service. Use fictional records only.

## Checks and limits

Run `python build.py` to regenerate the standalone page from the trusted template and cases. Run `node test_demo.cjs` with Node 18 or later for the decision flow. It tests a minimal simulated DOM. Use a real browser for visual checks. Run `python test_session.py` from the environment with the MCP dependency installed for an end-to-end protocol check.

Cases and solutions are inspectable teaching material. These examples do not grade real incidents. There are no measured learning outcomes, production detection claims or external integrations beyond the local MCP interface. This project was developed with AI assistance. The demo uses three fixed cases, with no requests to a model provider.
