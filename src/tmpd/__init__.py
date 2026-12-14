import tempfile
import sh
import click


@click.command()
@click.option("-c", "--command")
def main(command):
    args = {}
    if command:
        args = {"c": command}

    with tempfile.TemporaryDirectory(prefix="tmpd_") as tmpdir:
        with sh.pushd(tmpdir):
            try:
                sh.bash(**args, _fg=True)
            except sh.ErrorReturnCode:
                pass
