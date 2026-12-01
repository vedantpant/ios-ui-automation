iOS UI Automation Framework

A small end-to-end iOS UI automation framework built with Python, pytest, Appium, XCUITest, and SwiftUI.

The repository includes a custom SwiftUI application called AutomationPlayground that provides deterministic UI controls for learning and validating iOS automation techniques.

Tech Stack

Python
pytest
Appium Python Client
Appium Server
XCUITest Driver
Selenium
Pillow
Swift
SwiftUI
Xcode
iOS Simulator
Tested Environment

Python 3.12.5
pytest 9.2.0
Appium Server 4.0.1
XCUITest Driver 13.8.0
Node.js 26.13.0
npm 11.20.0
Xcode 26.0.1
iPhone 17 Pro Simulator
iOS 26.0
Test Coverage

The framework demonstrates:

Tap
Double tap
Long press
Text input
Numeric input
Clear/delete text
Keyboard actions
Picker wheel
Toggle ON/OFF
Slider interaction
Swipe
Scroll-to-element
Drag gestures
Add/delete items
Options dialogs
Navigation
Page Object Model
pytest fixtures
Parameterized boundary tests
Screenshots on failure
Visual color validation
Sequential end-to-end workflows
Pod Simulator Scenarios

The playground includes simulated Pod states for requirement-style testing.

Insulin

6 U -> NORMAL
5 U -> NORMAL
4 U -> LOW POD INSULIN / critical
Expiration

13 h -> NORMAL
12 h -> CHANGE POD SOON / warning
6 h -> CHANGE POD / critical
The suite also validates warning priority, CHANGE POD reset behavior, and banner colors.

Test Result

Current full regression result:

28 passed