import typer
from external.zenmpd import ZenMPD


app = typer.Typer(help="zit - Zen's Interactive Terminal for a silly geek")


@app.command()
def run(command: list[str]) -> None:
    """Issue a command to zit"""
    match command[0]:
        case "mpd":
            function = getattr(ZenMPD, command[1])
            match len(command):
                case 2:
                    results = function()
                case 3:
                    results = function(command[2])
                case _:
                    raise ValueError("Invalid number of command line arguments")
                
            print("zit: mpd", str(command), "returned", str(results))
        case _:
            print(f"zit: Unrecognized command: {command}!")


if __name__ == "__main__":
    app()