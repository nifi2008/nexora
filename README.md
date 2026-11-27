# NEXORA Calculator

A modern Android calculator built with Python + Kivy. Includes dark/light themes, expression preview, safe arithmetic evaluation, calculation history, copy result, percentage, sign toggle, square and square root.

## Build with GitHub Actions

1. Create a new GitHub repository.
2. Upload the contents of this folder to the repository root.
3. Push to `main` (or `master`) to trigger the workflow, or open **Actions → Build NEXORA Android APK → Run workflow**.
4. Download the `nexora-android-apk` artifact from the completed workflow run.

## Local build

```bash
python -m pip install buildozer cython==0.29.36
buildozer android debug
```

The APK is generated under `bin/`.

## Project structure

- `main.py` — Kivy UI and calculator logic
- `assets/nexora_logo.png` — app identity artwork
- `buildozer.spec` — Android packaging configuration
- `.github/workflows/android.yml` — GitHub Actions build pipeline

## Notes

The app evaluates arithmetic using a restricted Python AST visitor; it does not use `eval()`. The current release is a first build and should be tested on target Android devices before publishing. Advanced scientific functions are planned for later iterations. The selected theme is stored locally on the device.
