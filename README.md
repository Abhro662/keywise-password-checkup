# Keywise password checkup

**Try the live app:** [Keywise password checkup](https://abhro662.github.io/keywise-password-checkup/)


## Open the live preview from GitHub

1. Open the repository and select the **Code** tab.
2. Scroll to the README below the file list.
3. Click **Try the live app** at the top of the README.


A password strength checker and random password generator written in Python. The public version runs the Python code in the browser with [PyScript](https://docs.pyscript.net/), so passwords stay on the user's device while the app can be hosted as a static GitHub Pages site.

## Run it locally

1. Install Python 3 if it is not already installed.
2. Open a terminal in this folder and run `python -m http.server 8000`.
3. Open <http://localhost:8000> in a modern browser.

PyScript loads its browser runtime from `pyscript.net`, so an internet connection is needed the first time the app loads. No Python packages need to be installed.

## GitHub Pages

The app is hosted as a static site. In the repository, open **Settings → Pages** and choose **Deploy from a branch**, `main`, and `/(root)`. The app's entry page and Python source file must remain together in the repository root.

## Privacy

Password checking and generation run in the browser. The app does not send passwords to a server, save them, or use analytics. The Copy button writes to the clipboard only when the user chooses it. PyScript is downloaded from its public CDN to run Python in the browser; password values are not sent to that CDN. Avoid entering a password already used for an important account.

## Strength estimate

The label is a simple estimate based on length, character variety, and basic common-pattern checks. It is guidance, not a guarantee.

## License

MIT. See [LICENSE](LICENSE).
