# AI SaaS Platform

This repository contains infrastructure code for deploying resources on Azure and a placeholder for application configuration.

## Configuration

Application settings are read from environment variables defined in `.env` files. See `.env.example` for required entries.

Relevant variables are loaded in `app/core/config.py`:

- `CIAM_DOMAIN`
- `CLIENT_ID`
- `SIGNUP_FLOW`
- `PASSWORD_RESET_FLOW`

These values are used to construct the CIAM base URL.
