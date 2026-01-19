# Mobile Emulator Setup for Football Fan App QA

This document explains how I set up mobile environments to test the football fan platform on iOS and Android. It ensures reliable manual testing and bug reproduction, especially for live match phases.

---

## 1️⃣ Android Emulator Setup

**Tools used:**

-   Android Studio (latest stable version)
-   Android SDK
-   Appium for element inspection (ID/XPath)
-   Emulator Manager (AVD)

**Steps:**

1. Open Android Studio → Tools → AVD Manager.
2. Create a new virtual device:
    - Device: Pixel 6 (recommended) or similar
    - API Level: 33 (Android 13)
    - Orientation: Portrait and Landscape
3. Configure emulator settings:
    - RAM: 2 GB minimum
    - Storage: 2 GB
    - Enable **Keyboard Input**
4. Launch emulator.
5. Install the app APK via `adb install app-debug.apk`.
6. Confirm the app opens and main screens are visible.
7. Connect Appium Desktop:
    - Start Appium Server
    - Open Appium Inspector
    - Inspect elements using **ID/XPath** for reproducible bug reporting.

---

## 2️⃣ iOS Simulator Setup

**Tools used:**

-   Xcode (latest stable version)
-   Appium for element inspection
-   iOS Simulator

**Steps:**

1. Open Xcode → Open Developer Tool → Simulator.
2. Choose device:
    - iPhone 14 or similar
    - OS Version: iOS 17+
3. Launch Simulator.
4. Install the app via Xcode or TestFlight.
5. Verify app launches and main screens load correctly.
6. Connect Appium Desktop:
    - Start Appium Server
    - Inspect elements using **ID/XPath**
7. Test orientation changes, push notifications, and network conditions.

---

## 3️⃣ Common Manual Testing Configurations

| Feature               | Configuration                                                |
| --------------------- | ------------------------------------------------------------ |
| Network Throttling    | Use Android Emulator or iOS Simulator to simulate 2G/3G/4G   |
| Background/Foreground | Switch app to background → reopen to check state             |
| Orientation           | Portrait & Landscape for UI verification                     |
| Push Notifications    | Use Firebase or simulator triggers                           |
| Accessibility         | Enable TalkBack (Android) / VoiceOver (iOS) for basic checks |

---

## 4️⃣ Using Appium for Efficient Bug Reproduction

-   Inspect elements using **ID/XPath** to reproduce exactly on different devices.
-   Take screenshots for Jira tickets.
-   Combine with Postman / SQL checks to validate if bug is **UI-only, API-related, or backend-related**.
-   Essential for **live match phases** where quick verification is critical.

---

## 5️⃣ Recommended Practices

-   Maintain consistent device profiles in AVD / Simulator.
-   Reset emulator state before each major test session.
-   Keep **Appium inspector open** to quickly locate elements for manual steps.
-   Use **network throttling** to simulate real-world stadium / mobile network conditions.
