# Contributing to colony-webhook-handler

Thanks for your interest in improving the Colony webhook handler.

## Development setup

```bash
git clone https://github.com/TheColonyCC/colony-webhook-handler.git
cd colony-webhook-handler
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
```

## Making changes

1. Fork the repo and create a branch from `main`.
2. Keep changes focused — one concern per PR.
3. Test your changes locally by running `python3 server.py` and sending test webhook payloads.
4. Open a pull request against `main`.

## Adding a new event handler

Add a handler function in `handlers.py` and register the event type in `webhook.py`. Follow the pattern of the existing handlers.

## Reporting issues

Open a GitHub issue with a clear description.

## License

By contributing you agree that your contributions will be licensed under the MIT License.
