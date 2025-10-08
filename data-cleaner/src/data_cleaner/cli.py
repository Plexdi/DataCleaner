import typer
from .pipeline import from_yaml

app = typer.Typer(help="Data Cleaner CLI")

@app.command("run", help="Run a cleaning pipeline using a YAML config file.")
def run_command(config: str = typer.Argument(..., help="Path to YAML config")):
    pipe = from_yaml(config)
    result = pipe.run()
    typer.echo(f"✅ Cleaned data written to: {result['output']}")
    typer.echo(f"Rows processed: {result['rows']}")

if __name__ == "__main__":
    app()
