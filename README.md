# Ingenio

Ingenio is a native iOS game with 100 original puzzles in Spanish. It runs offline on iOS 17 or later and requires no account or third-party runtime dependencies.

## How to play

Tap the cover to continue where you left off, or swipe through the levels to pick any puzzle. Each puzzle tells a standalone mystery. Tap the chevron above the story to collapse it and make more room for the puzzle.

- Tap the light bulb for two hints, one at a time.
- Tap the pencil to open a separate notepad for the current puzzle.
- Use the curved arrow to undo your last move or the circular arrow to reset the board.
- Tap the checkmark to submit your answer. A correct answer reveals the ending and explains the solution.

You can revisit any solved puzzle to read its ending again.

The ten levels mix riddles and interactive boards. Puzzles are ordered by board size, constraints, and the number of steps needed to solve them. Difficulty may vary across puzzle types.

The layout switches from one column to two when the available width reaches 600 points. Ingenio saves your moves and progress on your device and stores notes in the app’s Documents directory. Deleting the app also deletes this data.

## Build and run

Open `Ingenio.xcodeproj` in Xcode, select the **Ingenio** scheme and an iPhone simulator, then press **⌘R** to run the app.

To install the app on a physical iPhone, add your Apple developer account in Xcode. Create `Local.xcconfig` alongside `Signing.xcconfig` and enter your Apple team ID and a unique bundle identifier. Git ignores this local file.

```xcconfig
DEVELOPMENT_TEAM = YOUR_TEAM_ID
INGENIO_BUNDLE_ID = com.example.ingenio
```

## Run the tests

Select a simulator in Xcode and press **⌘U** to check that the puzzle catalog loads, all symbols are available, and the views fit the tested screen sizes.

To replay the saved solutions and verify move history, run these commands from the project root.

```sh
mkdir -p .build
swiftc Ingenio/Puzzle.swift Checks/main.swift -o .build/verify
.build/verify
```

The generator checks board constraints and solutions through search, enumeration, or reverse construction. For text riddles, it combines calculations, finite searches, and reasoned answers. The Swift verifier tests the game engine against the saved solutions. These checks do not measure how difficult players find each puzzle.

## Regenerate the catalog and artwork

The project already includes the puzzle catalog and illustrations. To regenerate them and rebuild the Xcode project, run the following commands from the project root.

```sh
python3 Tools/catalog.py
uv run --with pillow python Tools/art.py
xcodegen generate
```
