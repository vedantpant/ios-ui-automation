import SwiftUI

struct ContentView: View {

    @State private var textValue = ""
    @State private var numberValue = ""
    @State private var toggleValue = false
    @State private var pickerValue = 50
    @State private var sliderValue = 50.0

    @State private var items = ["Item 1"]
    @State private var showOptions = false

    @State private var insulin = 6
    @State private var expirationHours = 13

    private let pickerValues = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

    var body: some View {

        NavigationStack {

            ScrollView {

                VStack(spacing: 24) {

                    Text("Automation Playground")
                        .font(.title2)
                        .bold()
                        .accessibilityIdentifier("playground_title")

                    Divider()

                    // MARK: Text Input

                    VStack(alignment: .leading) {

                        Text("Text Input")

                        TextField(
                            "Enter text",
                            text: $textValue
                        )
                        .textFieldStyle(.roundedBorder)
                        .submitLabel(.done)
                        .accessibilityIdentifier("text_input")
                    }

                    // MARK: Numeric Input

                    VStack(alignment: .leading) {

                        Text("Numeric Input")

                        TextField(
                            "Enter number",
                            text: $numberValue
                        )
                        .keyboardType(.numberPad)
                        .textFieldStyle(.roundedBorder)
                        .accessibilityIdentifier("number_input")
                    }

                    // MARK: Toggle

                    Toggle(
                        "Notifications",
                        isOn: $toggleValue
                    )
                    .accessibilityIdentifier("notifications_toggle")

                    // MARK: Picker

                    VStack(alignment: .leading) {

                        Text("Picker")

                        Picker(
                            "Value",
                            selection: $pickerValue
                        ) {
                            ForEach(
                                pickerValues,
                                id: \.self
                            ) { value in

                                Text("\(value)")
                                    .tag(value)
                            }
                        }
                        .pickerStyle(.wheel)
                        .accessibilityIdentifier("value_picker")
                    }

                    // MARK: Slider

                    VStack(alignment: .leading) {

                        Text("Slider Value: \(Int(sliderValue))")

                        Slider(
                            value: $sliderValue,
                            in: 0...100,
                            step: 1
                        )
                        .accessibilityIdentifier("value_slider")
                    }

                    Divider()

                    // MARK: Add/Delete

                    Button {
                        items.append(
                            "Item \(items.count + 1)"
                        )
                    } label: {

                        Label(
                            "Add Item",
                            systemImage: "plus.circle"
                        )
                    }
                    .accessibilityIdentifier("add_item_button")

                    ForEach(items, id: \.self) { item in

                        HStack {

                            Text(item)

                            Spacer()

                            Button {
                                items.removeAll {
                                    $0 == item
                                }
                            } label: {

                                Image(
                                    systemName: "xmark.circle.fill"
                                )
                                .foregroundStyle(.red)
                            }
                            .accessibilityIdentifier(
                                "delete_\(item)"
                            )
                        }
                    }

                    // MARK: Options

                    Button("Options") {
                        showOptions = true
                    }
                    .accessibilityIdentifier("options_button")

                    .confirmationDialog(
                        "Options",
                        isPresented: $showOptions
                    ) {

                        Button("Edit") { }

                        Button("Cancel", role: .cancel) { }
                    }

                    Divider()

                    // MARK: Pod Simulator Navigation

                    NavigationLink {
                        PodSimulatorView(
                            insulin: $insulin,
                            expirationHours: $expirationHours
                        )
                    } label: {

                        Text("Open Pod Simulator")
                    }
                    .accessibilityIdentifier(
                        "open_pod_simulator"
                    )

                    // Forces us to exercise scrolling

                    Spacer()
                        .frame(height: 250)

                    Text("Bottom of Page")
                        .accessibilityIdentifier(
                            "bottom_of_page"
                        )
                }
                .padding()
            }
            .navigationTitle("Actions")
        }
    }
}


// MARK: - Pod Simulator

struct PodSimulatorView: View {

    @Binding var insulin: Int
    @Binding var expirationHours: Int

    private var bannerText: String {

        if insulin < 5 {
            return "LOW POD INSULIN"
        }

        if expirationHours <= 6 {
            return "CHANGE POD"
        }

        if expirationHours <= 12 {
            return "CHANGE POD SOON"
        }

        return "NORMAL"
    }

    private var bannerState: String {

        if insulin < 5 {
            return "critical"
        }

        if expirationHours <= 6 {
            return "critical"
        }

        if expirationHours <= 12 {
            return "warning"
        }

        return "normal"
    }

    private var bannerColor: Color {

        switch bannerState {

        case "critical":
            return .red

        case "warning":
            return .yellow

        default:
            return .green
        }
    }

    var body: some View {

        ScrollView {

            VStack(spacing: 28) {

                Text("Pod Simulator")
                    .font(.title)
                    .bold()

                // MARK: Banner

                Text(bannerText)
                    .font(.headline)
                    .frame(
                        maxWidth: .infinity
                    )
                    .padding()
                    .background(bannerColor)
                    .foregroundStyle(
                        bannerState == "warning"
                        ? .black
                        : .white
                    )
                    .accessibilityIdentifier(
                        "pod_banner"
                    )
                    .accessibilityValue(
                        bannerState
                    )

                // MARK: Insulin

                Text("Remaining Insulin")

                HStack {

                    Button("-") {
                        insulin = max(
                            0,
                            insulin - 1
                        )
                    }
                    .accessibilityIdentifier(
                        "decrease_insulin"
                    )

                    Text("\(insulin) U")
                        .font(.title2)
                        .accessibilityIdentifier(
                            "remaining_insulin"
                        )

                    Button("+") {
                        insulin += 1
                    }
                    .accessibilityIdentifier(
                        "increase_insulin"
                    )
                }

                // MARK: Useful boundary presets

                HStack {

                    Button("6 U") {
                        insulin = 6
                    }
                    .accessibilityIdentifier("insulin_6")

                    Button("5 U") {
                        insulin = 5
                    }
                    .accessibilityIdentifier("insulin_5")

                    Button("4 U") {
                        insulin = 4
                    }
                    .accessibilityIdentifier("insulin_4")
                }


                Divider()

                Text("Expiration")

                HStack {

                    Button("13 h") {
                        expirationHours = 13
                    }
                    .accessibilityIdentifier(
                        "expiration_13"
                    )

                    Button("12 h") {
                        expirationHours = 12
                    }
                    .accessibilityIdentifier(
                        "expiration_12"
                    )

                    Button("6 h") {
                        expirationHours = 6
                    }
                    .accessibilityIdentifier(
                        "expiration_6"
                    )
                }

                Text(
                    "Expires in \(expirationHours) hours"
                )
                .accessibilityIdentifier(
                    "expiration_value"
                )

                Divider()

                Button("CHANGE POD") {
                    insulin = 6
                    expirationHours = 13
                }
                .buttonStyle(.borderedProminent)
                .accessibilityIdentifier(
                    "change_pod_button"
                )
            }
            .padding()
        }
        .navigationTitle("Pod")
    }
}


#Preview {
    ContentView()
}
