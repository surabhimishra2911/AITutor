# Repository Guidelines

## Project Structure & Modules
- .NET MAUI app hosting a Blazor WebView; core app files live in `App.xaml`, `MauiProgram.cs`, and `MainPage.xaml`.
- Web assets live in `wwwroot/` (`index.html`, `app.css`) and pull shared UI from the sibling `AITutor.Shared` project (styles, components).
- Platform specifics sit under `Platforms/` (Android, iOS, MacCatalyst, Windows). Update manifests/entitlements there when adding capabilities.
- Assets reside in `Resources/` (icons, splash, fonts); build outputs in `bin/` and `obj/` should stay uncommitted.

## Build, Test, and Development Commands
- Install workloads once: `dotnet workload install maui`.
- Restore dependencies: `dotnet restore AITutor.csproj`.
- Build for Android (Debug): `dotnet build AITutor.csproj -f net9.0-android -c Debug`.
- Run on an attached device/emulator: `dotnet build AITutor.csproj -t:Run -f net9.0-android`.
- Publish a release bundle: `dotnet publish AITutor.csproj -f net9.0-android -c Release`.
- Format before submitting: `dotnet format` (keeps C# style consistent with SDK defaults).

## Coding Style & Naming Conventions
- Use C# defaults: 4-space indentation, file-scoped namespaces when possible, `nullable` enabled; prefer async/await and `ILogger` for diagnostics.
- Naming: PascalCase for types/members/components, camelCase for locals/parameters; suffix async methods with `Async`; XAML names stay PascalCase.
- Keep DI registrations in `MauiProgram.cs`; prefer partial classes for XAML code-behind and minimal logic in `.xaml.cs` files.

## Testing Guidelines
- No test project lives here yet; add one alongside (e.g., `AITutor.Tests`) using xUnit or MSTest, naming files `*Tests.cs`.
- Target device/runtime in tests where relevant; prefer UI logic extraction to testable services in the shared library.
- Run tests with `dotnet test` once a suite exists; document manual device checks in PRs until then.

## Commit & Pull Request Guidelines
- Commit messages: concise, imperative (e.g., "Add Android splash routing"). Keep commits scoped to a single logical change.
- PRs should describe the change, list target platform(s) verified (Android/iOS/MacCatalyst/Windows), and link work items.
- Include before/after screenshots or screen recordings for UI-visible updates; note any manifest/entitlement changes.

## Security & Configuration Tips
- Do not commit secrets or API keys; load them from secure storage or environment variables per platform.
- Review `Platforms/*` manifests when adding permissions (camera, network, storage) and justify them in the PR.
- Keep sample data in `Resources/Raw` only; avoid embedding production data in assets or source.
