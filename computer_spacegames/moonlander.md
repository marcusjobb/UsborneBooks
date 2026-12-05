# Moonlander

**Book**: _[Computer Spacegames](https://drive.google.com/file/d/0Bxv0SsvibDMTNlMwTi1PTlVxc2M/view?resourcekey=0-kaU6eyAmIVhT3_H8RkHfHA)_  

**Author**: [Usborne Publishing](https://usborne.com/)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

You are at the controls of a lunar module that is taking a small team of astronauts down to the moon's surface. In order to land safely, you must slow down your descent, but that takes fuel, and you have only a limited supply. 

Your computer will tell you your starting height, speed, and fuel supply and ask how much fuel you wish to burn. It will then calculate your new height and speed. A burn of 5 will keep your speed constant, while a higher number will reduce it. Try to have your speed as close to zero as you can when you land. Can you land safely on the moon?

## Pseudocode

```plaintext
START
   SET time to 0, height to 500, speed to 50, fuel to 120
   LOOP
      SHOW time, height, speed and fuel
      IF there is fuel left THEN
         ASK how much to burn (0-30)
      LIMIT the burn to 0-30 and to the fuel left (no fuel means a burn of 0)
      NEW speed = speed - burn + 5
      TAKE the burn from the fuel
      IF the average of old and new speed reaches the ground THEN
         WORK OUT the speed at impact: speed + (5 - burn) * height / speed
         IF impact speed > 5 THEN PRINT "YOU CRASHED-ALL DEAD"
         IF impact speed is above 1 and at most 5 THEN PRINT "OK-BUT SOME INJURIES"
         IF impact speed <= 1 THEN PRINT "GOOD LANDING."
         STOP
      LOWER the height by the average speed
      ADD 1 to time
      speed = new speed
   END LOOP
END
```

## Flowchart

```mermaid
flowchart TD
    Start[Start] --> Init["Time 0, height 500, speed 50, fuel 120"]
    Init --> Show["Show time, height, speed, fuel"]
    Show --> Fuel{"Fuel left?"}
    Fuel -->|Yes| Ask["Ask for burn 0-30"]
    Fuel -->|No| Limit
    Ask --> Limit["Limit burn to 0-30 and to the fuel"]
    Limit --> Speed["New speed = speed - burn + 5, fuel - burn"]
    Speed --> Ground{"Average speed reaches the ground?"}
    Ground -->|No| Move["Height - average speed, time + 1"]
    Move --> Show
    Ground -->|Yes| Impact["Speed at impact = speed + (5 - burn) * height / speed"]
    Impact --> Verdict{"Impact speed?"}
    Verdict -->|"over 5"| Crash["YOU CRASHED-ALL DEAD"]
    Verdict -->|"over 1, up to 5"| Hurt["OK-BUT SOME INJURIES"]
    Verdict -->|"1 or less"| Good["GOOD LANDING."]
    Crash --> End[End]
    Hurt --> End
    Good --> End
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 CLS
20 PRINT "MOONLANDER"
30 LET T=0
40 LET H=500
50 LET V=50
60 LET F=120
70 PRINT "TIME";T,"HEIGHT";H
80 PRINT "VEL.";V,"FUEL";F
90 IF F=0 THEN GOTO 140
100 PRINT "BURN? (0-30)"
110 INPUT B
120 IF B<0 THEN LET B=0
130 IF B>30 THEN LET B=30
140 IF B>F THEN LET B=F
150 LET V1=V-B+5
160 LET F=F-B
170 IF (V1+V)/2>=H THEN GOTO 220
180 LET H=H-(V1+V)/2
190 LET T=T+1
200 LET V=V1
210 GOTO 70
220 LET V1=V+(5-B)*H/V
230 IF V1>5 THEN PRINT "YOU CRASHED-ALL DEAD"
240 IF V1>1 AND V1<=5 THEN PRINT "OK-BUT SOME INJURIES"
250 IF V1<=1 THEN PRINT "GOOD LANDING."
260 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System.Globalization;

class Moonlander
{
    static void Main()
    {
        int time = 0;
        double height = 500;
        int velocity = 50;
        int fuel = 120;
        int burn = 0;

        Console.WriteLine("MOONLANDER");

        while (true)
        {
            // A comma in BASIC jumps to the next half of the screen (column 16)
            Console.WriteLine(("TIME" + time).PadRight(16) + "HEIGHT" + Format(height));
            Console.WriteLine(("VEL." + velocity).PadRight(16) + "FUEL" + fuel);

            if (fuel > 0)
            {
                int? answer = AskForBurn();
                if (answer is null) return; // No more input: give up quietly
                burn = answer.Value;
            }

            if (burn < 0) burn = 0;
            if (burn > 30) burn = 30;
            if (burn > fuel) burn = fuel;

            int newVelocity = velocity - burn + 5;
            fuel -= burn;

            if ((newVelocity + velocity) / 2.0 >= height)
            {
                // You touch down part-way through this second: work out the speed at impact
                double impact = velocity > 0
                    ? velocity + (5 - burn) * height / velocity
                    : newVelocity;

                if (impact > 5) Console.WriteLine("YOU CRASHED-ALL DEAD");
                if (impact > 1 && impact <= 5) Console.WriteLine("OK-BUT SOME INJURIES");
                if (impact <= 1) Console.WriteLine("GOOD LANDING.");
                return;
            }

            height -= (newVelocity + velocity) / 2.0;
            time++;
            velocity = newVelocity;
        }
    }

    static int? AskForBurn()
    {
        while (true)
        {
            Console.WriteLine("BURN? (0-30)");
            string? line = Console.ReadLine();
            if (line is null) return null;
            if (int.TryParse(line.Trim(), out int burn)) return burn;
        }
    }

    static string Format(double number) => number.ToString(CultureInfo.InvariantCulture);
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. The `Lander` owns the physics, a `Touchdown` knows how hard you hit the ground, and `Instruments` lays out the read-out like the ZX81 did. Refactoring doesn't mean less code, it means code that is easier to change.

There is no randomness in Moonlander, so there is no seed: the same burns always give the same landing. Run it with `dotnet run`.

#### Program.cs

```csharp
// No dice in this game: the same burns always give the same landing.
var game = new MoonlanderGame(new Lander(), new ConsoleInput());
game.Run();
```

#### MoonlanderGame.cs

```csharp
// The game loop: show the instruments, ask for a burn, fly one second.
public class MoonlanderGame(Lander lander, IPlayerInput input)
{
    private readonly Instruments instruments = new();

    public void Run()
    {
        Console.WriteLine("MOONLANDER");
        int burn = 0;

        while (true)
        {
            instruments.Show(lander);

            // Out of fuel: no question, you just fall
            if (lander.HasFuel)
            {
                int? answer = input.AskForBurn();
                if (answer is null) return; // No more input: give up quietly
                burn = answer.Value;
            }

            Touchdown? touchdown = lander.FlyOneSecond(burn);
            if (touchdown is not null)
            {
                Console.WriteLine(touchdown.Verdict());
                return;
            }
        }
    }
}
```

#### Lander.cs

```csharp
// The lunar module: where it is, how fast it falls and how much fuel is left.
public class Lander
{
    private const int MaxBurn = 30;
    private const int Gravity = 5; // A burn of 5 keeps the speed constant

    public int Time { get; private set; }
    public double Height { get; private set; } = 500;
    public int Velocity { get; private set; } = 50;
    public int Fuel { get; private set; } = 120;

    public bool HasFuel => Fuel > 0;

    // Returns a touchdown if the ground arrives during this second, otherwise null
    public Touchdown? FlyOneSecond(int burn)
    {
        burn = Math.Clamp(burn, 0, Math.Min(MaxBurn, Fuel));

        int newVelocity = Velocity - burn + Gravity;
        Fuel -= burn;

        double distance = (newVelocity + Velocity) / 2.0;
        if (distance >= Height)
            return new Touchdown(ImpactSpeed(burn, newVelocity));

        Height -= distance;
        Time++;
        Velocity = newVelocity;
        return null;
    }

    // The ground arrives part-way through the second, so the speed at impact
    // is somewhere between the old and the new speed
    private double ImpactSpeed(int burn, int newVelocity) =>
        Velocity > 0 ? Velocity + (Gravity - burn) * Height / Velocity : newVelocity;
}
```

#### Touchdown.cs

```csharp
// How hard you hit the moon, and what the crew thinks of it.
public record Touchdown(double ImpactSpeed)
{
    public string Verdict() => ImpactSpeed switch
    {
        > 5 => "YOU CRASHED-ALL DEAD",
        > 1 => "OK-BUT SOME INJURIES",
        _ => "GOOD LANDING.",
    };
}
```

#### Instruments.cs

```csharp
using System.Globalization;

// The read-out on the dashboard, laid out like the ZX81 did it.
public class Instruments
{
    // A comma in BASIC jumps to the next half of the screen (column 16)
    private const int HalfScreen = 16;

    public void Show(Lander lander)
    {
        Console.WriteLine(("TIME" + lander.Time).PadRight(HalfScreen) + "HEIGHT" + Format(lander.Height));
        Console.WriteLine(("VEL." + lander.Velocity).PadRight(HalfScreen) + "FUEL" + lander.Fuel);
    }

    private static string Format(double number) => number.ToString(CultureInfo.InvariantCulture);
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "how much fuel do you burn?".
// Where the answer comes from is somebody else's problem.
public interface IPlayerInput
{
    // Null when there is no more input
    int? AskForBurn();
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public int? AskForBurn()
    {
        while (true)
        {
            Console.WriteLine("BURN? (0-30)");
            string? line = Console.ReadLine();
            if (line is null) return null;
            if (int.TryParse(line.Trim(), out int burn)) return burn;
        }
    }
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
def ask_for_burn():
    while True:
        print("BURN? (0-30)")
        try:
            line = input()
        except EOFError:
            return None
        try:
            return int(line.strip())
        except ValueError:
            pass  # Not a whole number: ask again


def main():
    time = 0
    height = 500.0
    velocity = 50
    fuel = 120
    burn = 0

    print("MOONLANDER")

    while True:
        # A comma in BASIC jumps to the next half of the screen (column 16)
        print(f"TIME{time}".ljust(16) + f"HEIGHT{height:g}")
        print(f"VEL.{velocity}".ljust(16) + f"FUEL{fuel}")

        if fuel > 0:
            answer = ask_for_burn()
            if answer is None:
                return  # No more input: give up quietly
            burn = answer

        burn = max(0, min(30, burn, fuel))

        new_velocity = velocity - burn + 5
        fuel -= burn

        if (new_velocity + velocity) / 2 >= height:
            # You touch down part-way through this second: work out the speed at impact
            if velocity > 0:
                impact = velocity + (5 - burn) * height / velocity
            else:
                impact = new_velocity

            if impact > 5:
                print("YOU CRASHED-ALL DEAD")
            if 1 < impact <= 5:
                print("OK-BUT SOME INJURIES")
            if impact <= 1:
                print("GOOD LANDING.")
            return

        height -= (new_velocity + velocity) / 2
        time += 1
        velocity = new_velocity


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;

public class Moonlander {
    private static final BufferedReader IN = new BufferedReader(new InputStreamReader(System.in));

    public static void main(String[] args) throws IOException {
        int time = 0;
        double height = 500;
        int velocity = 50;
        int fuel = 120;
        int burn = 0;

        System.out.println("MOONLANDER");

        while (true) {
            // A comma in BASIC jumps to the next half of the screen (column 16)
            System.out.println(pad("TIME" + time) + "HEIGHT" + format(height));
            System.out.println(pad("VEL." + velocity) + "FUEL" + fuel);

            if (fuel > 0) {
                Integer answer = askForBurn();
                if (answer == null) return; // No more input: give up quietly
                burn = answer;
            }

            if (burn < 0) burn = 0;
            if (burn > 30) burn = 30;
            if (burn > fuel) burn = fuel;

            int newVelocity = velocity - burn + 5;
            fuel -= burn;

            if ((newVelocity + velocity) / 2.0 >= height) {
                // You touch down part-way through this second: work out the speed at impact
                double impact = velocity > 0
                        ? velocity + (5 - burn) * height / velocity
                        : newVelocity;

                if (impact > 5) System.out.println("YOU CRASHED-ALL DEAD");
                if (impact > 1 && impact <= 5) System.out.println("OK-BUT SOME INJURIES");
                if (impact <= 1) System.out.println("GOOD LANDING.");
                return;
            }

            height -= (newVelocity + velocity) / 2.0;
            time++;
            velocity = newVelocity;
        }
    }

    private static Integer askForBurn() throws IOException {
        while (true) {
            System.out.println("BURN? (0-30)");
            String line = IN.readLine();
            if (line == null) return null;
            try {
                return Integer.parseInt(line.trim());
            } catch (NumberFormatException e) {
                // Not a whole number: ask again
            }
        }
    }

    private static String pad(String text) {
        return String.format("%-16s", text);
    }

    private static String format(double number) {
        return number == Math.floor(number) ? String.valueOf((long) number) : String.valueOf(number);
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`.

#### Main.java

```java
public class Main {
    // No dice in this game: the same burns always give the same landing.
    public static void main(String[] args) {
        MoonlanderGame game = new MoonlanderGame(new Lander(), new ConsoleInput());
        game.run();
    }
}
```

#### MoonlanderGame.java

```java
import java.util.Optional;
import java.util.OptionalInt;

// The game loop: show the instruments, ask for a burn, fly one second.
public class MoonlanderGame {
    private final Lander lander;
    private final PlayerInput input;
    private final Instruments instruments = new Instruments();

    public MoonlanderGame(Lander lander, PlayerInput input) {
        this.lander = lander;
        this.input = input;
    }

    public void run() {
        System.out.println("MOONLANDER");
        int burn = 0;

        while (true) {
            instruments.show(lander);

            // Out of fuel: no question, you just fall
            if (lander.hasFuel()) {
                OptionalInt answer = input.askForBurn();
                if (answer.isEmpty()) return; // No more input: give up quietly
                burn = answer.getAsInt();
            }

            Optional<Touchdown> touchdown = lander.flyOneSecond(burn);
            if (touchdown.isPresent()) {
                System.out.println(touchdown.get().verdict());
                return;
            }
        }
    }
}
```

#### Lander.java

```java
import java.util.Optional;

// The lunar module: where it is, how fast it falls and how much fuel is left.
public class Lander {
    private static final int MAX_BURN = 30;
    private static final int GRAVITY = 5; // A burn of 5 keeps the speed constant

    private int time = 0;
    private double height = 500;
    private int velocity = 50;
    private int fuel = 120;

    public int time() { return time; }
    public double height() { return height; }
    public int velocity() { return velocity; }
    public int fuel() { return fuel; }

    public boolean hasFuel() {
        return fuel > 0;
    }

    // Returns a touchdown if the ground arrives during this second
    public Optional<Touchdown> flyOneSecond(int burn) {
        burn = Math.max(0, Math.min(burn, Math.min(MAX_BURN, fuel)));

        int newVelocity = velocity - burn + GRAVITY;
        fuel -= burn;

        double distance = (newVelocity + velocity) / 2.0;
        if (distance >= height)
            return Optional.of(new Touchdown(impactSpeed(burn, newVelocity)));

        height -= distance;
        time++;
        velocity = newVelocity;
        return Optional.empty();
    }

    // The ground arrives part-way through the second, so the speed at impact
    // is somewhere between the old and the new speed
    private double impactSpeed(int burn, int newVelocity) {
        return velocity > 0 ? velocity + (GRAVITY - burn) * height / velocity : newVelocity;
    }
}
```

#### Touchdown.java

```java
// How hard you hit the moon, and what the crew thinks of it.
public record Touchdown(double impactSpeed) {
    public String verdict() {
        if (impactSpeed > 5) return "YOU CRASHED-ALL DEAD";
        if (impactSpeed > 1) return "OK-BUT SOME INJURIES";
        return "GOOD LANDING.";
    }
}
```

#### Instruments.java

```java
// The read-out on the dashboard, laid out like the ZX81 did it.
public class Instruments {
    // A comma in BASIC jumps to the next half of the screen (column 16)
    private static final int HALF_SCREEN = 16;

    public void show(Lander lander) {
        System.out.println(pad("TIME" + lander.time()) + "HEIGHT" + format(lander.height()));
        System.out.println(pad("VEL." + lander.velocity()) + "FUEL" + lander.fuel());
    }

    private static String pad(String text) {
        return String.format("%-" + HALF_SCREEN + "s", text);
    }

    private static String format(double number) {
        return number == Math.floor(number) ? String.valueOf((long) number) : String.valueOf(number);
    }
}
```

#### PlayerInput.java

```java
import java.util.OptionalInt;

// The game only needs "how much fuel do you burn?".
// Where the answer comes from is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    OptionalInt askForBurn();
}
```

#### ConsoleInput.java

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.OptionalInt;

public class ConsoleInput implements PlayerInput {
    private final BufferedReader reader = new BufferedReader(new InputStreamReader(System.in));

    @Override
    public OptionalInt askForBurn() {
        while (true) {
            System.out.println("BURN? (0-30)");
            String line;
            try {
                line = reader.readLine();
            } catch (IOException e) {
                line = null; // Treat a broken input like no more input
            }
            if (line == null) return OptionalInt.empty();
            try {
                return OptionalInt.of(Integer.parseInt(line.trim()));
            } catch (NumberFormatException e) {
                // Not a whole number: ask again
            }
        }
    }
}
```

</details>

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <iostream>
#include <optional>
#include <sstream>
#include <string>

using namespace std;

// A comma in BASIC jumps to the next half of the screen (column 16)
string pad(const string& text) {
    return text.size() < 16 ? text + string(16 - text.size(), ' ') : text;
}

string format(double number) {
    ostringstream out;
    out << number;
    return out.str();
}

optional<int> askForBurn() {
    string line;
    while (true) {
        cout << "BURN? (0-30)" << endl;
        if (!getline(cin, line)) return nullopt;
        try {
            size_t used = 0;
            int burn = stoi(line, &used);
            if (line.find_first_not_of(" \t\r", used) == string::npos) return burn;
        } catch (...) {
            // Not a whole number: ask again
        }
    }
}

int main() {
    int time = 0;
    double height = 500;
    int velocity = 50;
    int fuel = 120;
    int burn = 0;

    cout << "MOONLANDER" << endl;

    while (true) {
        cout << pad("TIME" + to_string(time)) << "HEIGHT" << format(height) << endl;
        cout << pad("VEL." + to_string(velocity)) << "FUEL" << fuel << endl;

        if (fuel > 0) {
            optional<int> answer = askForBurn();
            if (!answer) return 0; // No more input: give up quietly
            burn = *answer;
        }

        if (burn < 0) burn = 0;
        if (burn > 30) burn = 30;
        if (burn > fuel) burn = fuel;

        int newVelocity = velocity - burn + 5;
        fuel -= burn;

        if ((newVelocity + velocity) / 2.0 >= height) {
            // You touch down part-way through this second: work out the speed at impact
            double impact = velocity > 0
                ? velocity + (5 - burn) * height / velocity
                : newVelocity;

            if (impact > 5) cout << "YOU CRASHED-ALL DEAD" << endl;
            if (impact > 1 && impact <= 5) cout << "OK-BUT SOME INJURIES" << endl;
            if (impact <= 1) cout << "GOOD LANDING." << endl;
            return 0;
        }

        height -= (newVelocity + velocity) / 2.0;
        time++;
        velocity = newVelocity;
    }
}
```

</details>

## Explanation

In Moonlander you control the descent of a lunar module. Every second you choose how much fuel to burn: a burn of 5 keeps your speed constant, more slows you down and less lets the moon pull you faster. You start 500 up, falling at 50, with 120 units of fuel. When the fuel is gone the computer stops asking and you simply fall.

The clever part is the landing. The ground usually arrives part-way through a second, so line 220 works out the speed at the moment of impact instead of at the end of the second. Land at 1 or less and it is a good landing, up to 5 means injuries, anything faster is a crash.

The modern versions add one guard the book doesn't have: if you are hovering or climbing (speed 0 or less) when you touch down, they use the new speed instead of dividing by zero.

## Challenges

1. **Fuel Limit**: Experiment with reducing or increasing the initial fuel supply to adjust difficulty.
2. **Velocity Tolerance**: Change the thresholds for a safe landing.
3. **Height Variation**: Start from a different initial height to make the game easier or harder.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spacegames](./).

