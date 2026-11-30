# Private AI Document Assistant

A Python AI assistant that lets you store private documents encrypted on your machine and ask questions about them, without sending your data to an outside AI or cloud service.

All encryption, chunking, and searching runs locally.

## Problem It Solves

Businesses want AI to answer questions from their own documents, like policies, manuals, and internal notes. The risk is that those documents contain private data and get uploaded to a third-party AI.

This tool solves that by:

1. Encrypting every document before it is saved
2. Decrypting only in memory when you ask a question
3. Searching only inside your own document, never calling an outside model

## Features

- **Local encryption:** Documents are encrypted with Fernet (AES) before they are saved
- **Automatic key management:** A key is generated once and reused from `key.key`
- **Document chunking:** Long documents are split into readable chunks without cutting mid-sentence
- **Keyword search:** Questions are matched to the most relevant chunk by keyword overlap
- **Interactive menu:** Add documents and ask questions from the terminal
- **No API keys:** No network calls, no outside model, no cloud

## How It Works
