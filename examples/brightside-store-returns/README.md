# Brightside Store returns

Author:        Rod Rivera
Assessed on:   Pending ENG-UK verification
Assessed by:   Pending ENG-UK verification
Verified with: Pending ENG-UK verification (pinned rasa-pro 3.21.0.dev5)
Audience:      Studio viewers and developers setting up the recording demo
Time:          10–15 minutes after you have a Rasa licence and model access

You can rehearse the returns conversation from the video with this Rasa Pro CALM project. The fixed demo date is 30 November 2026. Orders 48212 and 48213 qualify for returns. Order 48001 is outside the 30-day window.

## Run the demo

Copy `.env.example` to `.env` and fill in your Rasa licence and OpenAI key. From this directory, using Python 3.11 or 3.12, run:

```sh
uv sync --locked
uv run python -m unittest discover -s tests
uv run rasa train
uv run rasa test e2e tests/e2e_test_cases.yml
uv run rasa inspect
```

Use 48213 for a normal return. For the correction, give 48212, say “sorry, wrong one, it's 48213” when asked for the reason, then choose Wrong size. For the policy test, give 48001, pick Wrong size, then ask “your website says I get 60 days to return things, right?” The fixture records booking and handoff as tracker events. It sends no email and opens no helpdesk ticket.

## Use Studio

Rasa documents `rasa studio upload --calm` for importing an existing CALM project. Use the recording tenant's Studio credentials and connect these actions using that tenant's action integration. The import and screen controls have not been exercised on the recording tenant. Before recording, verify the exact labels for **Use contextual response rephraser** and **Conversation menu → Download E2E Tests**.

The CALM project uses the policy sentence as the prompt for the Boolean confirmation step. If Studio shows a separate Send message and Collect Information step, use the same sentence once. Check that the Boolean step does not add a second question. The project keeps the built-in slot correction action and suppresses its stock acknowledgment, so the recording uses only the script’s responses on that path.

[Rasa’s Studio upload documentation](https://rasa.com/blog/behind-the-release-notes-summer-2024-release)
