# Graph Report - my_eyes  (2026-11-28)

## Corpus Check
- 76 files · ~34,199 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 41 file(s) not represented in the graph (top: .xml 15, (none) 5, .plist 4)

## Summary
- 788 nodes · 1005 edges · 64 communities (48 shown, 16 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `470d404b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- simulator_screen.dart
- README.md
- plate_painter.dart
- vision_viewport.dart
- vision.dart
- home_screen.dart
- ads.dart
- media.dart
- My Eyes — See Through My Eyes
- filters.dart
- eye_test_screen.dart
- AppDelegate
- widget_test.dart
- redesign_test.dart
- ad_banner.dart
- package:material_ui/material_ui.dart
- vision_picker_screen.dart
- app_settings.dart
- app_icon.dart
- vision_copy.dart
- onboarding_example.dart
- comparison_screen.dart
- make
- main.dart
- dependencies
- palette_contrast_test.dart
- image_frame.dart
- eye_test_test.dart
- manifest.json
- guidance_screen.dart
- Illustration sources
- ../i18n/copy.dart
- explore_screen.dart
- StatelessWidget
- simulation_settings.dart
- flutter_launcher_icons
- flutter_native_splash
- copy.dart
- dart:async
- dart:ui
- hero_card.dart
- pubspec.yaml
- package:flutter_test/flutter_test.dart
- dev_dependencies
- glasses_matrices.dart
- page_column.dart
- package:my_eyes/vision/vision.dart
- android_12
- analysis_options.yaml
- machado.dart
- flutter
- web
- MainActivity.kt
- AppSettings
- LaunchImage.imageset/README.md
- privacy-policy-draft.md

## God Nodes (most connected - your core abstractions)
1. `My Eyes — See Through My Eyes` - 18 edges
2. `dependencies` - 11 edges
3. `flutter_launcher_icons` - 10 edges
4. `flutter_native_splash` - 9 edges
5. `5. Functional specifications and acceptance criteria` - 9 edges
6. `Illustration sources` - 8 edges
7. `Photorealistic scene sources` - 7 edges
8. `VisionFilter` - 6 edges
9. `make()` - 6 edges
10. `My Eyes · Nhìn qua đôi mắt của tôi` - 6 edges

## Surprising Connections (you probably didn't know these)
- `VisionPicker` --inherits--> `StatefulWidget`  [EXTRACTED]
  lib/screens/vision_picker_screen.dart → None  _Bridges community 3 → community 16_
- `AdBanner` --inherits--> `StatefulWidget`  [EXTRACTED]
  lib/widgets/ad_banner.dart → None  _Bridges community 3 → community 14_
- `OnboardingExample` --inherits--> `StatefulWidget`  [EXTRACTED]
  lib/widgets/onboarding_example.dart → None  _Bridges community 3 → community 20_
- `Explore` --inherits--> `StatelessWidget`  [EXTRACTED]
  lib/screens/explore_screen.dart → None  _Bridges community 32 → community 33_
- `Guidance` --inherits--> `StatelessWidget`  [EXTRACTED]
  lib/screens/guidance_screen.dart → None  _Bridges community 33 → community 29_

## Import Cycles
- None detected.

## Communities (64 total, 16 thin omitted)

### Community 0 - "simulator_screen.dart"
Cohesion: 0.03
Nodes (49): _baseZoom, _blocked, build, _cameraWanted, _cameraWork, _captureError, _capturing, category (+41 more)

### Community 1 - "README.md"
Cohesion: 0.05
Nodes (30): CRUD cho dữ liệu lưu của game, Nguồn tham khảo, CRUD cho dự án demo, Thực hiện từng thực thể, Điều chỉnh theo stack và phạm vi, 2D visual refresh (2026-11-18), Reproduce the visual/accessibility review, Screen design (+22 more)

### Community 2 - "plate_painter.dart"
Cohesion: 0.05
Nodes (29): blueYellow, creditsFor, Group, missLine, missRate, redGreen, Score, suggestedMode (+21 more)

### Community 3 - "vision_viewport.dart"
Cohesion: 0.07
Nodes (31): MyEyes, _MyEyesState, Comparison, _ComparisonState, EyeTest, _EyeTestState, Home, _HomeState (+23 more)

### Community 4 - "vision.dart"
Cohesion: 0.06
Nodes (29): b, _blueConeMatrix, c, correct, _encoded, g, generate, grayscale (+21 more)

### Community 5 - "home_screen.dart"
Cohesion: 0.06
Nodes (24): accent, build, _busy, _chooseType, createState, description, _explore, _finishOnboarding (+16 more)

### Community 6 - "ads.dart"
Cohesion: 0.07
Nodes (21): Ads, _androidBanner, bannerUnitId, enabled, init, _iosBanner, privacyOptionsRequired, showPrivacyOptions (+13 more)

### Community 7 - "media.dart"
Cohesion: 0.08
Nodes (20): deleteTempCapture, deleteTempCapture, bytes, codec, data, _decodePreview, decoder, encodePng (+12 more)

### Community 8 - "My Eyes — See Through My Eyes"
Cohesion: 0.08
Nodes (26): 10. Proposed repository layout, 11. Implementation roadmap, 12. Test plan and traceability, 13. Risks and mitigation, 14. Release gates and definition of done, 15. Open decisions and assumptions, 16. Reference starting points, 17. Handoff status (+18 more)

### Community 9 - "filters.dart"
Cohesion: 0.09
Nodes (21): allFilters, blur, categoryOf, correct, defaultCorrectionFor, defaultFilterFor, effect, filterCatalog (+13 more)

### Community 10 - "eye_test_screen.dart"
Cohesion: 0.09
Nodes (17): _answer, build, colors, createState, _index, _isDots, mode, _oddSwatch (+9 more)

### Community 11 - "AppDelegate"
Cohesion: 0.12
Nodes (6): Flutter, AppDelegate, SceneDelegate, RunnerTests, Testing, UIKit

### Community 12 - "widget_test.dart"
Cohesion: 0.11
Nodes (8): completed, getBool, getString, main, noSuchMethod, setBool, setString, _values

### Community 13 - "redesign_test.dart"
Cohesion: 0.12
Nodes (11): capture, imageWidgets, main, preferences, prefs, previewDirectory, previewKey, pumpAndSettle (+3 more)

### Community 14 - "ad_banner.dart"
Cohesion: 0.14
Nodes (12): _ad, AdBanner, _AdBannerState, build, createState, didChangeDependencies, dispose, initState (+4 more)

### Community 15 - "package:material_ui/material_ui.dart"
Cohesion: 0.15
Nodes (7): FilterCategory, showImageSourceSheet, build, category, ModeControls, onSelect, settings

### Community 16 - "vision_picker_screen.dart"
Cohesion: 0.15
Nodes (11): build, createState, filter, group, note, _runTest, _selected, title (+3 more)

### Community 17 - "app_settings.dart"
Cohesion: 0.14
Nodes (11): _languageKey, locale, _localeOf, _prefs, restore, setLanguage, setThemeMode, _store (+3 more)

### Community 18 - "app_icon.dart"
Cohesion: 0.15
Nodes (8): AppIcon, AppIcons, build, color, icon, monochrome, restart, size

### Community 19 - "vision_copy.dart"
Cohesion: 0.15
Nodes (10): categoryNote, categoryTitle, filterName, filterNote, groupNote, groupTitle, modeName, modeNote (+2 more)

### Community 20 - "onboarding_example.dart"
Cohesion: 0.17
Nodes (9): build, createState, dispose, image, initState, _load, OnboardingExample, _OnboardingExampleState (+1 more)

### Community 21 - "comparison_screen.dart"
Cohesion: 0.15
Nodes (10): build, category, createState, description, frame, image, program, settings (+2 more)

### Community 22 - "make"
Cohesion: 0.19
Nodes (3): make(), line(), poly()

### Community 23 - "main.dart"
Cohesion: 0.17
Nodes (8): build, createState, dispose, initState, main, prefs, _settings, _theme

### Community 24 - "dependencies"
Cohesion: 0.17
Nodes (12): dependencies, app_settings, camera, flutter, google_mobile_ads, image, image_picker, material_ui (+4 more)

### Community 25 - "palette_contrast_test.dart"
Cohesion: 0.18
Nodes (8): contrast, features, fromARGB, main, rgba, simulated, x, y

### Community 26 - "image_frame.dart"
Cohesion: 0.18
Nodes (8): build, filter, image, ImageFrame, label, program, severity, split

### Community 27 - "eye_test_test.dart"
Cohesion: 0.18
Nodes (6): _diffAs, _gray, main, _maxDiff, _rgba, worst

### Community 28 - "manifest.json"
Cohesion: 0.18
Nodes (10): background_color, description, display, icons, name, orientation, prefer_related_applications, short_name (+2 more)

### Community 29 - "guidance_screen.dart"
Cohesion: 0.20
Nodes (4): build, finish, Guidance, program

### Community 30 - "Illustration sources"
Cohesion: 0.22
Nodes (8): blueYellow.webp, broad.webp, compare.webp, hero.webp, Illustration sources, recovery.webp, redGreen.webp, typical.webp

### Community 31 - "../i18n/copy.dart"
Cohesion: 0.22
Nodes (5): asset, id, Scene, scenes, tip

### Community 32 - "explore_screen.dart"
Cohesion: 0.22
Nodes (5): build, Explore, _openReference, openScene, _SceneLibrary

### Community 33 - "StatelessWidget"
Cohesion: 0.22
Nodes (8): _DotPlate, _QuestionHeader, _Result, _SwatchGrid, _Entry, _FilterRow, _Heading, VisionEffectOverlay

### Community 34 - "simulation_settings.dart"
Cohesion: 0.22
Nodes (6): filter, mode, select, setSeverity, severity, VisionFilter

### Community 35 - "flutter_launcher_icons"
Cohesion: 0.22
Nodes (9): flutter_launcher_icons, adaptive_icon_background, adaptive_icon_foreground, adaptive_icon_foreground_inset, adaptive_icon_monochrome, android, image_path, ios (+1 more)

### Community 36 - "flutter_native_splash"
Cohesion: 0.25
Nodes (8): flutter_native_splash, android, color, color_dark, image, image_dark, ios, web

### Community 37 - "copy.dart"
Cohesion: 0.29
Nodes (4): Copy, LocalText, t, words

### Community 40 - "hero_card.dart"
Cohesion: 0.29
Nodes (4): body, build, HeroCard, illustration

### Community 41 - "pubspec.yaml"
Cohesion: 0.29
Nodes (6): description, environment, sdk, name, publish_to, version

### Community 43 - "dev_dependencies"
Cohesion: 0.33
Nodes (6): dev_dependencies, flutter_launcher_icons, flutter_lints, flutter_native_splash, flutter_test, sdk

### Community 44 - "glasses_matrices.dart"
Cohesion: 0.40
Nodes (4): broadTintRedGreenMatrix, monocularRedTintMatrix, notchRedGreenMatrix, tritanTintMatrix

### Community 45 - "page_column.dart"
Cohesion: 0.40
Nodes (3): build, children, PageColumn

### Community 47 - "android_12"
Cohesion: 0.40
Nodes (5): color, color_dark, image, image_dark, android_12

### Community 48 - "analysis_options.yaml"
Cohesion: 0.50
Nodes (3): analyzer, exclude, include

### Community 49 - "machado.dart"
Cohesion: 0.50
Nodes (3): deutanMatrices, protanMatrices, tritanMatrices

### Community 50 - "flutter"
Cohesion: 0.50
Nodes (4): flutter, assets, shaders, uses-material-design

### Community 51 - "web"
Cohesion: 0.50
Nodes (4): web, background_color, generate, theme_color

## Knowledge Gaps
- **367 isolated node(s):** `Testing`, `words`, `t`, `prefs`, `_settings` (+362 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 569 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `VisionFilter` connect `simulation_settings.dart` to `simulator_screen.dart`, `vision_viewport.dart`, `filters.dart`, `vision_picker_screen.dart`, `image_frame.dart`?**
  _High betweenness centrality (0.010) - this node is a cross-community bridge._
- **What connects `Testing`, `words`, `t` to the rest of the system?**
  _367 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `simulator_screen.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.03389830508474576 - nodes in this community are weakly interconnected._
- **Why does `VisionMode` connect `filters.dart` to `eye_test_screen.dart`, `vision.dart`?**
  _High betweenness centrality (0.010) - this node is a cross-community bridge._
- **Should `README.md` be split into smaller, more focused modules?**
  _Cohesion score 0.052564102564102565 - nodes in this community are weakly interconnected._
- **Why does `LocalText` connect `copy.dart` to `comparison_screen.dart`?**
  _High betweenness centrality (0.006) - this node is a cross-community bridge._
- **Should `plate_painter.dart` be split into smaller, more focused modules?**
  _Cohesion score 0.05263157894736842 - nodes in this community are weakly interconnected._