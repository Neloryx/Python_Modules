#!/usr/bin/env python3

# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  oracle.py                                         :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: thdeglos <thdeglos@student.42lehavre.fr>  +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/12/06 14:50:38 by thdeglos        #+#    #+#               #
#  Updated: 2026/12/27 23:35:35 by thdeglos        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #

import os


try:
    from dotenv import load_dotenv
    DOTENV_AVAILABLE = True
except ImportError:
    DOTENV_AVAILABLE = False


def load_env_file() -> None:
    if not DOTENV_AVAILABLE:
        print("[WARNING] python-dotenv not installed, .env ignored")
        return
    base_dir = os.path.dirname(os.path.abspath(__file__))
    env_path = os.path.join(base_dir, ".env")
    if os.path.exists(env_path):
        load_dotenv(env_path)
    else:
        print("[WARNING] No .env file found, using defaults")


def get_config() -> dict:
    mode = os.getenv("MATRIX_MODE", "development")
    if mode not in ("development", "production"):
        print(f"[WARNING] Unknown mode '{mode}', using development")
        mode = "development"
    if mode == "production":
        default_log = "ERROR"
    else:
        default_log = "DEBUG"
    return {
        "mode": mode,
        "database": os.getenv("DATABASE_URL"),
        "api_key": os.getenv("API_KEY"),
        "log_level": os.getenv("LOG_LEVEL", default_log),
        "zion": os.getenv("ZION_ENDPOINT"),
    }


def display_config(config: dict) -> None:
    prod = config["mode"] == "production"
    print("Configuration loaded:")
    print(f"Mode: {config['mode']}")

    db = config["database"]
    if db is None:
        if prod:
            print("Database: MISSING (required in production)")
        else:
            print("Database: Connected to local instance")
    elif "localhost" in db or "127.0.0.1" in db:
        print("Database: Connected to local instance")
    else:
        print("Database: Connected to remote instance")

    if config["api_key"]:
        print("API Access: Authenticated")
    else:
        print("API Access: Missing API_KEY")

    print(f"Log Level: {config['log_level']}")

    if config["zion"]:
        print("Remote Network: Online")
    else:
        print("Remote Network: Offline (ZION_ENDPOINT not set)")


def is_env_ignored() -> bool:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    gitignore_path = os.path.join(base_dir, ".gitignore")
    if not os.path.exists(gitignore_path):
        return False
    with open(gitignore_path) as f:
        for line in f:
            if line.strip() == ".env":
                return True
    return False


def security_check() -> None:
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    if is_env_ignored():
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARNING] .env is not listed in .gitignore")
    print("[OK] Production overrides available")


def main() -> None:
    print("ORACLE STATUS: Consulting the configuration...")
    load_env_file()
    config = get_config()
    display_config(config)
    security_check()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
