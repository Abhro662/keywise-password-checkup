# Keywise password checkup

A tiny, dependency-free password strength checker and secure password generator. It runs entirely in the browser and can be hosted as a static site with GitHub Pages.

## Try it locally

Open `index.html` in a modern browser. There is no install step, build process, backend, or account needed.

## Publish with GitHub Pages

1. Create a **public** repository on GitHub.
2. Upload `index.html`, `README.md`, `LICENSE`, and `.gitignore` from this folder to the repository root.
3. In the repository, open **Settings → Pages**.
4. Under **Build and deployment**, choose **Deploy from a branch**, select the `main` branch and `/ (root)`, then save.
5. GitHub will show the published site URL in the Pages settings after it deploys.

The URL will be public, so anyone with it can open the app. The app itself does not send or save passwords.

## Privacy

Password checks and generation happen in the user's browser. This project contains no server, analytics, or password storage. The Copy button writes to the clipboard only when the user chooses it. Hosting on GitHub Pages serves the static files; it does not make this app send entered passwords to GitHub. Avoid entering a password already used for an important account.

## Strength estimate

The strength label is a simple on-page estimate based on length and character variety, with basic checks for common patterns. It is guidance, not a guarantee.

## License

MIT. See [LICENSE](LICENSE).
