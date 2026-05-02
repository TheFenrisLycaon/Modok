"""
CLI entry point for Modok using Google Fire.
"""

import os
import fire

# Importing core functionalities
from modok.setup import setup as modok_setup
from modok.quick_capture import quick_capture
from modok.misc import random_file_from_dir
from modok.directories import initial_check
from modok.daily_note import (
    daily_note_bullet_journal_append,
    daily_note_bullet_journal_pregenerate_check,
    daily_note_moc_append,
    daily_note_moc_pregenerate_check,
)
from modok.capture import (
    capture_link,
    capture_thought,
    capture_event,
    capture_task,
    capture_reminder,
    capture_meal,
    capture_sleep,
    capture_medicine,
    capture_mood,
    capture_water_intake,
    capture_exercise,
    capture_transaction,
    capture_symptom,
)
from modok.notes import create_note, delete_note, move_note, view_note
from rich import print


class Config:
    """Shows configurable options."""

    def setup(self) -> None:
        """A setup wizard to configure modok."""
        modok_setup()

    def check(self, dir_code: str) -> None:
        """A Check Wizard which validates if a directory exists with dir_code provided."""
        ccc_dir = initial_check(dir_code)
        ccc_check = os.path.isdir(ccc_dir)
        if ccc_check:
            print("The directory exists")
        else:
            print("The directory does not exist")


class Capture:
    """Capture a note using predefined flows."""

    def thought(self, name: str, summary: str, content: str) -> None:
        """Got a thought, capture it!"""
        capture_thought(name, summary, content)

    def link(self, url: str) -> None:
        """Got a url/link? Capture it."""
        capture_link(url)

    def event(self, name: str, Type: str, location: str, summary: str, status: str) -> None:
        """Capture an event"""
        capture_event(name, Type, location, summary, status)

    def task(
        self,
        name: str,
        status: str,
        priority: str,
        labels: str,
        dependencies: str = "NULL",
        parent_task: str = "NULL",
        sub_task: str = "NULL",
    ) -> None:
        """Capture a todo task"""
        capture_task(name, status, priority, labels, dependencies, parent_task, sub_task)

    def reminder(self, name: str, priority: str, labels: str, time_to_remind: str) -> None:
        """Capture a reminder."""
        capture_reminder(name, priority, labels, time_to_remind)

    def meal(self, name: str, time: str, Type: str, calories: str, taken: str) -> None:
        """Capture a meal."""
        capture_meal(name, time, Type, calories, taken)

    def sleep(self, Name: str, Type: str, Hours: str, Time: str) -> None:
        """Capture a nap."""
        capture_sleep(Name, Type, Hours, Time)

    def medicine(self, name: str, time: str, Type: str, taken: str) -> None:
        """Capture your medicine."""
        capture_medicine(name, time, Type, taken)

    def mood(self, name: str, status: str, reason: str) -> None:
        """Capture your mood."""
        capture_mood(name, status, reason)

    def water_intake(self, name: str, time: str, amount: str) -> None:
        """Capture your water intake."""
        capture_water_intake(name, time, amount)

    def exercise(self, name: str, time: str, cohort: str, status: str) -> None:
        """Capture your exercise/workouts."""
        capture_exercise(name, time, cohort, status)

    def transaction(self, name: str, time: str, type: str, amount: str, account: str, invoice_url: str) -> None:
        """Capture a transaction."""
        capture_transaction(name, time, type, amount, account, invoice_url)

    def symptom(self, name: str, status: str) -> None:
        """Capture a symptom."""
        capture_symptom(name, status)


class Notes:
    """Notes specific commands."""

    def create(self, dir_code: str, note_name: str, note_body: str) -> None:
        """Create a note in your desired directory."""
        create_note(dir_code, note_name, note_body)

    def view(self, dir_code: str, note_name: str) -> None:
        """View a note in your desired directory."""
        view_note(dir_code, note_name)

    def move(self, old_dir_code: str, new_dir_code: str, note_name: str) -> None:
        """Move a note from/to your desired directory."""
        move_note(old_dir_code, new_dir_code, note_name)

    def delete(self, dir_code: str, note_name: str) -> None:
        """Deleted a note from your desired directory."""
        delete_note(dir_code, note_name)


class DailyNote:
    """Daily Note Specific Commands."""

    def append(self, content: str) -> None:
        """Append your daily note MOC using modok."""
        daily_note_moc_pregenerate_check()
        daily_note_moc_append(content)


class CLIApp:
    """
    Modok CLI
    """

    def __init__(self) -> None:
        self.config = Config()
        self.capture = Capture()
        self.notes = Notes()
        self.daily_note = DailyNote()

    def quick_capture(self, name: str, content: str) -> None:
        """Quickly capture a note in your inbox."""
        quick_capture(name, content)

    def bullet_journal(self, content: str) -> None:
        """Capture a bullet point to your journal."""
        daily_note_bullet_journal_pregenerate_check()
        daily_note_bullet_journal_append(content)

    def random_note(self, dir_code: str = "04A") -> None:
        """View a random note from your vault."""
        random_file_from_dir(dir_code)


def main() -> None:
    """Main Function, aka CLI app."""
    fire.Fire(CLIApp)


if __name__ == "__main__":
    main()
