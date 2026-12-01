## Overview

This repository contains a Python client-server simulation of a **Shared Data Space** subscription-based to-do list and team chat system. Multiple clients connect to a central server over sockets (`localhost:5937`), enter a nickname, add tasks/messages in real time, and share updates through a common data space backed by local files.

## Key Features & Architecture

- **Client-Server & Multithreading:** `Server.py` manages concurrent client connections, broadcasts task/join updates, and tracks active sessions, while `Client.py` runs separate threads for sending tasks and receiving real-time messages.
- **Shared Data Space Model:** Uses local storage (`Data_storage.py`) to persist task history with timestamps and usernames in `todo_log.json` and maintain unique member records in `members.txt`.
- **Real-Time Team Workflow:** Demonstrates multi-user task sharing, subscriber notifications, graceful exit via `exit`, and resilience to abrupt client disconnections.
