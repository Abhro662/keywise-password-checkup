"""Keywise password checkup logic, running in-browser with PyScript."""

import re
import secrets

from pyscript import document, when, window

PASSWORD = document.querySelector("#password")
STRENGTH = document.querySelector("#strength")
FILL = document.querySelector("#fill")
FEEDBACK = document.querySelector("#feedback")
METER = document.querySelector('[role="meter"]')
TOGGLE = document.querySelector("#toggle")
COPY = document.querySelector("#copy")
LENGTH = document.querySelector("#length")
LENGTH_VALUE = document.querySelector("#lengthValue")

LABELS = ["Very weak", "Weak", "Fair", "Good", "Strong"]
COLORS = ["#c84b45", "#d4774a", "#d5a63b", "#76a85c", "#23805a"]
WIDTHS = [8, 25, 48, 73, 100]
COMMON_START = re.compile(r"^(password|qwerty|letmein|welcome|123456)", re.IGNORECASE)
REPEATED_CHARACTERS = re.compile(r"(.)\1{2,}")
RULES = {
    "length": lambda value: len(value) >= 12,
    "upper": lambda value: any(char.islower() for char in value)
    and any(char.isupper() for char in value),
    "number": lambda value: any(char.isdigit() for char in value),
    "symbol": lambda value: any(not char.isalnum() for char in value),
}


def score_password(value: str) -> int:
    """Return a simple 0-4 strength estimate for the entered password."""
    if not value:
        return 0

    score = 0
    if len(value) >= 8:
        score += 1
    if len(value) >= 12:
        score += 1
    if any(char.islower() for char in value) and any(
        char.isupper() for char in value
    ):
        score += 1
    if any(char.isdigit() for char in value) and any(
        not char.isalnum() for char in value
    ):
        score += 1

    if REPEATED_CHARACTERS.search(value):
        score = min(score, 1)
    if COMMON_START.search(value):
        score = 0
    return score


def update_strength() -> None:
    value = PASSWORD.value
    score = score_password(value)

    STRENGTH.textContent = LABELS[score] if value else "Waiting for input"
    FILL.style.width = f"{WIDTHS[score]}%" if value else "0%"
    FILL.style.background = COLORS[score] if value else "#cbd4cd"
    METER.setAttribute("aria-valuenow", str(score) if value else "0")

    if not value:
        FEEDBACK.textContent = "Your password is checked only in this page."
    elif score < 2:
        FEEDBACK.textContent = "Try making it longer and less predictable."
    elif score < 4:
        FEEDBACK.textContent = "A few tweaks could make it harder to guess."
    else:
        FEEDBACK.textContent = "Nice work. A unique password for each account is best."

    for rule, check in RULES.items():
        element = document.querySelector(f'[data-rule="{rule}"]')
        element.classList.toggle("ok", bool(value) and check(value))

    COPY.disabled = not bool(value)


@when("input", "#password")
def on_password_input(_event):
    update_strength()


@when("click", "#toggle")
def toggle_password(_event):
    show_password = PASSWORD.type == "password"
    PASSWORD.type = "text" if show_password else "password"
    TOGGLE.textContent = "Hide" if show_password else "Show"
    TOGGLE.setAttribute(
        "aria-label", "Hide password" if show_password else "Show password"
    )


@when("input", "#length")
def update_length(_event):
    LENGTH_VALUE.textContent = LENGTH.value


def generate_password(length: int) -> str:
    """Create a random password using Python's secrets module."""
    groups = [
        "ABCDEFGHJKLMNPQRSTUVWXYZ",
        "abcdefghijkmnopqrstuvwxyz",
        "23456789",
        "!@#$%&*+-_?",
    ]
    characters = [secrets.choice(group) for group in groups]
    alphabet = "".join(groups)
    characters.extend(secrets.choice(alphabet) for _ in range(length - len(characters)))
    secrets.SystemRandom().shuffle(characters)
    return "".join(characters)


@when("click", "#generate")
def on_generate(_event):
    PASSWORD.value = generate_password(int(LENGTH.value))
    PASSWORD.type = "text"
    TOGGLE.textContent = "Hide"
    TOGGLE.setAttribute("aria-label", "Hide password")
    update_strength()
    PASSWORD.focus()


@when("click", "#copy")
async def copy_password(_event):
    try:
        await window.navigator.clipboard.writeText(PASSWORD.value)
        FEEDBACK.textContent = "Copied to your clipboard."
    except Exception:
        PASSWORD.select()
        window.document.execCommand("copy")
        FEEDBACK.textContent = "Copied to your clipboard."
