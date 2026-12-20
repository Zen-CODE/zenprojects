import typer
from external.zenmpd import ZenMPD
from rich.pretty import pprint
import httpx
from rich.json import JSON
from rich.console import Console


class ZIT:
    """Zen's Introspective Terminal"""

    app = typer.Typer(help="zit - Zen's Interactive Terminal for a silly geek")


    @staticmethod
    def show_results(results: any) -> None:
        """Display the results of our command"""
        if isinstance(results, (tuple, list)):
            for result in results:
                ZIT.show_results(result)
        elif isinstance(results, (dict, str, int)):
            Console().print(JSON.from_data(results))
        elif results is None:
            print("❇️")
        else:
            print(f"Unexpected type: {type(results)}")

    @staticmethod
    def get_wcg_stats():
        """Show World COmpute Grid stats"""
        verification_code = "01845b06637f534840e4af428f555729"
        member_name = "zenkey.zencode@gmail.com"
        url = f"https://www.worldcommunitygrid.org/api/members/{member_name}"\
            f"/results?code={verification_code}"
        return httpx.get(url).json()
        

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
            case "wcg":
                results = ZIT.get_wcg_stats()
            case _:
                results = [f"Unrecognised command {command[0]}"]

        ZIT.show_results(results)


if __name__ == "__main__":
    ZIT.app()