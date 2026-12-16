# Python 128: Setup Guide

Do this **before** Workshop 1. It takes 30 to 45 minutes. If a step fails, stop, take a screenshot of the error, and bring it to the session: arrive 15 minutes early and we will fix it together.

You will install five things: Python, VS Code, Git, Node.js, and Command Code.

## Before you start: the terminal

The terminal is a window where you type commands instead of clicking. You will use it every week.

- **macOS:** open the app called **Terminal** (press Cmd+Space, type "Terminal").
- **Windows:** open **Windows Terminal** or **PowerShell** from the Start menu. Do not use the old "Command Prompt".

Type a command, press Enter, read what comes back. That is all there is to it.

## 1. Python

1. Go to [python.org/downloads](https://www.python.org/downloads/) and download the latest version.
2. Run the installer. **Windows: tick "Add python.exe to PATH"** on the first screen before clicking Install.
3. Close the terminal, open a new one, and check:

| macOS | Windows |
|---|---|
| `python3 --version` | `python --version` |

You should see `Python 3.12` or higher.

## 2. VS Code

Download from [code.visualstudio.com](https://code.visualstudio.com/) and install with the default options. Open it once to check it starts.

## 3. Git

- **macOS:** type `git --version` in the terminal. If it is not installed, macOS offers to install it. Accept.
- **Windows:** download from [git-scm.com](https://git-scm.com/) and install with the default options.

Check with `git --version`. We do not use Git until Workshop 9, but installing it now saves time later.

## 4. Node.js

Command Code is built on Node.js and needs **version 22 or newer**. It refuses to start on older versions.

1. Download the **LTS** version from [nodejs.org](https://nodejs.org/).
2. Install with the default options.
3. Open a **new** terminal and check: `node -v`

You should see `v22` or higher.

## 5. Command Code

Install it:

```
npm i -g command-code@latest
```

Then check it works. Note the command name is different on Windows:

| | macOS / Linux | Windows |
|---|---|---|
| Check version | `cmd --version` | `cmdc --version` |
| Log in | `cmd login` | `cmdc login` |
| Start | `cmd` | `cmdc` |

On Windows the name is `cmdc` because `cmd` already means something else there. The rest of the course materials write `cmd`; Windows users type `cmdc`.

**Log in:** run the login command. A browser window opens. Create an account, click **Authorize**, and return to the terminal. You should see "Logged in as" followed by your name.

**Plan:** your mentor will tell you which plan to choose and who pays for it. Do not pick one before then.

## 6. Final check

Run each of these. If all five print a version number, you are ready.

```
python3 --version      (Windows: python --version)
git --version
node -v
code --version
cmd --version          (Windows: cmdc --version)
```

If `code --version` fails but VS Code opens normally from your applications, that is fine.

## If something goes wrong

| What you see | Likely cause | Fix |
|---|---|---|
| "command not found" or "not recognized" right after installing | The terminal was open during the install | Close the terminal and open a new one |
| `python` not found on Windows | "Add to PATH" was not ticked | Run the Python installer again, choose Modify, tick it |
| Command Code refuses to start and mentions Node | Node is older than 22 | Install the LTS version from nodejs.org again |
| `npm i -g` fails with "permission denied" on macOS | npm cannot write to its global folder | Bring it to the session; do not use `sudo` on your own |
| On Windows, `cmd` opens a black window and nothing else | That is the Windows shell, not Command Code | Type `exit`, then use `cmdc` |
| Browser does not open at login | Blocked by the browser or a firewall | Copy the link printed in the terminal into your browser |

Still stuck? That is normal. Bring the laptop and the screenshot.
