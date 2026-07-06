TitanInjector
=====

**TitanInjector [PRO]** — x64/x86 Windows DLL injector with kernel-mode support.  
Comes bundled with **ModMenu [YimMenuV2]** for **GTA V Enhanced**.

---

## Release Archives

| Archive | Contents |
|---------|----------|
| `TitanInjector [PRO] - x64 + ModMenu [YimMenuV2].rar` | TitanInjector PRO x64 injector + YimMenuV2 DLL for GTA V Enhanced | **Password: `titan`** |

---

## How to Use (GTA V Enhanced + ModMenu)

1. **Extract** `TitanInjector [PRO] - x64 + ModMenu [YimMenuV2].rar`.
2. **Launch GTA V Enhanced** and wait until you are in Story Mode or online lobby.
3. **Run** `TitanInjectorPRO64.exe` as **Administrator**.
4. In the injector window:
   - **Process**: Select `GTA5_Enhanced.exe` from the process list.
   - **DLL**: Browse and select the included `ModMenu [YimMenuV2].dll`.
   - Click **Inject**.
5. Once injected, press **F5** (or the configured hotkey) inside the game to open the mod menu.
6. Use the menu to navigate and toggle features as desired.

> **Note**: Always run the injector as Administrator. Some features may require disabling your antivirus or adding an exclusion for the injector folder.

---

## Features

- Supports x86 and x64 processes and modules
- Kernel-mode injection feature (driver required)
- Manual map of kernel drivers (driver required)
- Injection of pure managed images without proxy dll
- Windows 7 cross-session and cross-desktop injection
- Injection into native processes (those having only ntdll loaded)
- Calling custom initialization routine after injection
- Unlinking module after injection
- Injection using thread hijacking
- Injection of x64 images into WOW64 process
- Image manual mapping
- Injection profiles

Manual map features:

- Relocations, import, delayed import, bound import
- Hiding allocated image memory (driver required)
- Static TLS and TLS callbacks
- Security cookie
- Image manifests and SxS
- Make module visible to GetModuleHandle, GetProcAddress, etc.
- Support for exceptions in private memory under DEP
- C++/CLI images are supported (use 'Add loader reference' in this case)

Supported OS: Win7 - Win10 x64 - Win11x64

## Build

Open `TitanInj.sln` in Visual Studio and build for **x64** or **Win32** configuration.  
Pre-built binaries are available in `build/x64/Release/` and `build/Win32/Release/`.

## License

TitanInj is licensed under the MIT License. Dependencies are under their respective licenses.

[![Build status](https://ci.appveyor.com/api/projects/status/eu6lpbla89gjgy5m?svg=true)](https://ci.appveyor.com/project/DarthTon/titaninj)
