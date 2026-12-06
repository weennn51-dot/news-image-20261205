from pathlib import Path
import shutil

SOURCE = Path(__file__).parent / "entry.png"
DESTINATION = Path("/output/entry.png")
DESTINATION.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SOURCE, DESTINATION)
