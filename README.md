
# Pokémon Platinum Kaizo Display

PlatinumKaizoDisplay is a program developed for the romhack **Pokémon Platinum Kaizo** that automatically retrieves game data and generates images of caught Pokémon and upcoming trainers. Those images refresh in real time and can be added to OBS to display the current state of the game.

### Layout example
<img width="1920" alt="Layout example" src="https://github.com/user-attachments/assets/8a3cdf96-5b9c-4792-a90d-9d16bf7dccb2" />

---

### Table of contents

- [How to use](#-how-to-use)
- Interface tabs
    - [Trainer](#-trainer)
    - [Boxes](#-boxes)
    - [Party](#-party)
    - [Installation](#-installation)
    - [Logs](#-logs)
- [Is this a virus ??](#is-this-a-virus-)
- [Contact](#-contact)<br />
<br />

## How to use

Download then unzip the [latest overlay version](https://github.com/Sykless/PlatinumKaizoDisplay/releases) in the folder of your choice (_avoid protected folders like C:\Program Files_). Then, run PlatinumKaizoDisplay.exe. It should display the [Installation](#-installation) tab. From this point on, follow the instructions displayed on the screeen. <br />

Whenever you want the images on your overlay, PlatinumKaizoDisplay.exe should be running and PlatinumKaizoDisplay.lua be attached to DeSmuME. <br />
<br />

## Trainer

Automatically determine the next trainer battles

<img width="800" alt="image" src="https://github.com/user-attachments/assets/f00c93c4-996d-4052-b637-eadd990babaa" />

<br />
<br />

**Options**

| Option | Description |
|---|---|
| Show Held Items | Displays the items held by the trainer's Pokémon |
| Show Background | Displays a custom background for each trainer |

<br />

**Optional trainers**

Optional fights are skipped by default when calculating the next trainer battle. Each zone can be checked or unchecked to display those battles in the layout. <br />
<br />

## Boxes

Displays the contents of your PC boxes.

<img width="800" alt="image" src="https://github.com/user-attachments/assets/a19c4dad-a58d-42bb-b7b3-e3ff97f519cc" />

<br />
<br />

**Box Options**
| Option | Description |
|---|---|
| Show Held Items | Displays each Pokémon's held item |
| Show Background | Displays a custom background mimicking PC boxes |
| Show Multiple Boxes | Cycles through several boxes instead of showing only one |
| Display time | Time spent on each box, in seconds |

**Dead Options**
| Option | Description |
|---|---|
| Show Background | Displays a custom background mimicking PC boxes |
| Custom Size | Customize the number of columns and rows for better layout intergation (default 6x5) | <br />
<br />

## Party

Displays your current team.

<img width="800" alt="image" src="https://github.com/user-attachments/assets/e10ee86d-03ba-4be9-88fa-0a0be455fae9" />

<br />
<br />

**Options**
| Option | Description |
|---|---|
| Show Held Items | Displays each Pokémon's held item |
| Show Status | Displays status conditions (burn, paralysis, sleep…) |
| Show HP | Displays current HP | <br />
<br />

## Logs

Mostly for debug purposes. If something is not working as intended, your answer is maybe in there. <br />
<br />

## Installation

Detailed instructions on how to setup the overlay. This tab will automatically open at first execution, so just launch the program and follow the instructions

<img width="800" alt="image" src="https://github.com/user-attachments/assets/60b22ac6-00b4-459d-89fe-752de6500735" /> <br />
<br />


## Is this a virus ??

I'm like 50% sure my app is 100% safe and will not destroy your PC

On a more serious note, you might get the message below on first execution, basically telling you Windows does not know the program, which is fair

If you don't feel like trusting a random developer on the internet (good call), the source code is fully available if you want to give it a read, or ask your favourite dev friend to review it for you. If you really have no dev friend, you could always ask chichever AI service if my code will break your PC (please don't though, fuck AI)

Alternatively, you can also download the source code and [run your custom application](#run-your-custom-application) from the section down below

<img width="650" height="448" alt="image" src="https://github.com/user-attachments/assets/10e026cf-73fb-4588-92d6-66bec199ccb7" /> <br />
<br />

## Run your custom application

If you really don't trust the executable I generated, you can still download the source code and run your own app. This has the added benefit of allowing you to edit the code and add custom features if you feel like it.

To do so, you will need to install Python, and run the file [src/main.py](https://github.com/Sykless/PlatinumKaizoDisplay/blob/master/src/main.py) with Python. You can even create your own executable using PyInstaller, the command to execute is also located at the top of [src/main.py](https://github.com/Sykless/PlatinumKaizoDisplay/blob/master/src/main.py). <br />
<br />

# Contact
- Discord : [@Sykless](https://discord.com/users/553570197202665473)
- Twitch : [@TristanPelleteuse](https://www.twitch.tv/tristanpelleteuse)
