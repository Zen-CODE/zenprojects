import typer
from external.zenmpd import ZenMPD
from rich.pretty import pprint


class ZIT:
    """Zen's Introspective Terminal"""

    app = typer.Typer(help="zit - Zen's Interactive Terminal for a silly geek")


    def show_results(results: any) -> None:
        """Display the results of our command"""
        if isinstance(results, (tuple, list)):
            for result in results:
                ZIT.show_results(result)
        elif isinstance(results, (dict, str, int)):
            pprint(results, expand_all=True)
        else:
            pprint(f"Unexpected type: {type(results)}")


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
                        results = [f"mpd: Unrecognised commands {command}"]
            case _:
                results = [f"Unrecognised command {command[0]}"]

        ZIT.show_results(results)


if __name__ == "__main__":
    ZIT.app()