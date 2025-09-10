# Overview

This is a Telegram bot application designed to moderate group chats by automatically detecting and removing messages containing URLs or links. The bot operates as an anti-spam solution that helps group administrators maintain clean discussions by preventing non-admin users from sharing links. When a link is detected, the bot warns the user and deletes the offending message.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Bot Framework
The application is built using the `python-telegram-bot` library, which provides a comprehensive wrapper around the Telegram Bot API. This choice enables asynchronous message handling and provides built-in support for various Telegram features like inline keyboards and user role checking.

## Core Components

### Message Processing Pipeline
- **URL Detection Engine**: Uses regular expressions to identify HTTP/HTTPS URLs and common web address patterns in incoming messages
- **Authorization System**: Checks user permissions by querying the Telegram API to determine if users have administrator or creator privileges
- **Moderation Actions**: Implements a two-step response - sends a warning message mentioning the user, then deletes the original message containing the link

### User Interface
- **Welcome Flow**: Provides a localized greeting in Khmer language with an inline keyboard button for easy group integration
- **Group Integration**: Includes deep linking functionality to streamline the process of adding the bot to groups

### Logging System
Implements Python's built-in logging module for debugging and monitoring bot operations, with INFO-level logging enabled for tracking message processing and error handling.

## Design Patterns

### Asynchronous Architecture
The bot uses Python's asyncio framework to handle multiple concurrent operations, ensuring responsive message processing even under high message volumes.

### Handler-Based Routing
Implements separate handlers for different types of interactions:
- Command handlers for `/start` command
- Message handlers for processing regular chat messages

### Permission-Based Access Control
Distinguishes between regular users and administrators, applying link filtering rules only to non-privileged users while allowing administrators to share links freely.

# External Dependencies

## Telegram Bot API
Primary integration with Telegram's official Bot API for:
- Receiving and sending messages
- User permission checking
- Group management operations
- Inline keyboard functionality

## Python Libraries
- **python-telegram-bot (v22.3)**: Main framework for Telegram bot development
- **asyncio**: Built-in Python library for asynchronous programming
- **re**: Built-in regex library for URL pattern matching
- **logging**: Built-in logging framework for application monitoring

## Runtime Environment
The bot requires environment configuration for the Telegram bot token, typically provided through environment variables for security purposes.