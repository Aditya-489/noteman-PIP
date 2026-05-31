import click
from noteman.db import init_db
from noteman.notes import create_note
from noteman.gather import list_all,get_note
from noteman.remove import remove_note
from noteman.Linx import SHORTCUTS, show_shortcuts

@click.group()
def cli():
    init_db()


@click.command()
@click.argument("title")
@click.argument("content")
def make(title:str,content:str) -> None:
    """Create a new note with the given title and content."""
    create_note(title,content)

@click.command()
@click.option("--i",type=int,help="ID of the note")
@click.option("--t",type=str,help="title of the note")
@click.option("--a","show_all",is_flag=True,help="List all notes")
def get(i:int=None,t:str=None,show_all:bool=False) -> None :
    """Get a note by ID or title, or list all notes."""
    if show_all:
        list_all()
    elif i is not None or t is not None:
        get_note(note_id=i,note_title=t)
    else:
        print("Please provide either --i or --t or --a")

@click.command()
@click.option("--i",type=int,help="ID of the note")
@click.option("--t",type=str,help="title of the note")
def kick(i:int=None,t:str=None) -> None:
    """Remove a note by ID or title."""
    if i is not None or t is not None:
        remove_note(note_id=i,note_title=t)
    else:
        print("Please provide either --i or --t")

@click.command()
@click.option(
    "--cat",
    default=None,
    type=click.Choice(list(SHORTCUTS.keys()), case_sensitive=False),
    help=(
        "Filter by category: cursor | function | process | text | history | misc. "
        "Omit to see all."
    ),
)
def cuts(cat: str = None) -> None:
    """Show Linux terminal shortcuts, optionally filtered by category."""
    show_shortcuts(category=cat)

cli.add_command(kick)
cli.add_command(make)
cli.add_command(get)
cli.add_command(cuts)
