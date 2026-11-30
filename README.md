# dev-toolkit

Small, practical command-line tools written in Python. MIT licensed.

## Tools

### organizer.py
Sorts the files in a folder into subfolders by type (images, documents, videos, audio, archives, code).

```bash
python organizer.py path/to/folder
```

### duplicates.py
Finds duplicate files in a folder (and its subfolders) by comparing content hashes. It only reports duplicates and never deletes anything.

```bash
python duplicates.py path/to/folder
```

## Requirements
Python 3.9 or newer. No external dependencies.

## Running the tests
```bash
pip install pytest
pytest
```

## Roadmap
- [ ] Dry-run mode for the organizer
- [ ] Custom category rules from a config file
- [ ] Option to move duplicates to a review folder

## Contributing
Issues and pull requests are welcome.

## License
MIT
