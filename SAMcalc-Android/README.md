# SAMcalc for Android · preview

Open the calculator, type sqrt(2) and tap Calculate. Use Examples to try research commands. The included SAMcalc 3.3.0 engine runs locally. No account, model or network permission is needed.

## Work with your AI chat

1. Tap **Copy complete guide for AI** or choose a shorter scientific or research guide.
2. Paste into your preferred chat and ask your question. Copy the suggested command block.
3. Tap **Paste from AI**. Review up to six commands, edit or run locally.
4. Review the receipt. **Copy result for AI** copies the displayed commands and output. Paste it into your chat to discuss the results.

The clipboard is shared outside the app. Only share information you intend to disclose. The app does not save history. Precision applies to scientific expressions. Research commands use the assumptions in the guide. This mobile interface exposes a subset of the engine.

## Build the debug APK

Use JDK 17, Gradle 8.9, Python 3.12 and the Android SDK with platform 35. From this directory run

    python3 -B -m unittest discover -s tests
    gradle :app:assembleDebug

Find app/build/outputs/apk/debug/app-debug.apk. Targets 64-bit ARM and x86 Android 7 or later. Test builds use temporary debug keys. A later test build may require uninstalling the previous one. The repository workflow belongs at the repository root with the project in SAMcalc-Android/.

## Guess my number

Tap **Guess my number** and choose 3–30 questions. Or type **guess** for eight questions or **guess 30** for the largest range and tap Calculate. Keep your number secret and answer yes or no. You can lie once. Undo reverses the last tap, even at the reveal. Closing the game ends it.

The game uses the ordered decision table from Duck/ui/guess.gz and the range-splitting strategy from Duck/ui/guess.py (DRX-000116). The capacity command reports counts through 49. Interactive play uses the table through 30.
