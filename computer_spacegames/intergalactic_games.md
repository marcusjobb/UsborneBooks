# Intergalactic Games

**Book**: _[Computer Spacegames](https://drive.google.com/file/d/0Bxv0SsvibDMTNlMwTi1PTlVxc2M/view?resourcekey=0-kaU6eyAmIVhT3_H8RkHfHA)_  

**Author**: [Usborne Publishing](https://usborne.com/)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

You are the engineer in charge of launching a satellite into orbit for New Century TV during the First Intergalactic Games. The crucial decisions about the angle and speed of the rocket rest entirely on your shoulders. Can you successfully place the satellite into orbit?

## Pseudocode

```plaintext
START
   PRINT game title "INTERGALACTIC GAMES"
   GENERATE random height (H) for the satellite (1 to 100)
   DISPLAY the target height for the satellite
   LOOP for 8 attempts
      INPUT angle (A)
      INPUT speed (V)
      CALCULATE deviation from correct angle (A)
      CALCULATE deviation from correct speed (V)
      IF deviations within acceptable limits THEN
         PRINT success message
         EXIT loop
      ELSE
         PROVIDE feedback on errors
   END LOOP
   PRINT failure message if unsuccessful
END
```

## Flowchart

```mermaid
flowchart TD
    Start[Start] --> PrintTitle["Print 'INTERGALACTIC GAMES'"]
    PrintTitle --> RandomHeight["Generate random height (H)"]
    RandomHeight --> PrintHeight["Print target height"]
    PrintHeight --> AttemptsLoop["For 1 to 8 attempts"]
    AttemptsLoop --> InputAngle["Input angle (A)"]
    InputAngle --> InputSpeed["Input speed (V)"]
    InputSpeed --> CalculateAngle["Calculate angle deviation"]
    CalculateAngle --> CalculateSpeed["Calculate speed deviation"]
    CalculateSpeed --> CheckSuccess["Are deviations within limits?"]
    CheckSuccess -->|Yes| Success["Print success and exit"]
    CheckSuccess -->|No| Feedback["Provide feedback"]
    Feedback --> AttemptsLoop
    AttemptsLoop -->|After 8 Attempts| Failure["Print failure"]
    Success --> End["End"]
    Failure --> End
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 PRINT "INTERGALACTIC GAMES"
20 LET H=INT(RND*100+1)
30 PRINT "YOU MUST LAUNCH A SATELLITE"
40 PRINT "TO A HEIGHT OF ";H
50 FOR G=1 TO 8
60 PRINT "ENTER ANGLE (0-90)"
70 INPUT A
80 PRINT "ENTER SPEED (0-40000)"
90 INPUT V
100 LET A=A-ATN(H/3)*180/3.14159
110 LET V=V-3000*SQR(H+1/H)
120 IF ABS(A)<2 AND ABS(V)<100 THEN GOTO 200
130 IF A<-2 THEN PRINT "TOO SHALLOW"
140 IF A>2 THEN PRINT "TOO STEEP"
150 IF V<-100 THEN PRINT "TOO SLOW"
160 IF V>100 THEN PRINT "TOO FAST"
170 NEXT G
180 PRINT "YOU'VE FAILED"
190 PRINT "YOU'RE FIRED"
200 STOP
210 PRINT "YOU'VE DONE IT"
220 PRINT "NCTV WINS-THANKS TO YOU"
230 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Globalization;

class IntergalacticGames
{
    static void Main()
    {
        Random rnd = new Random();
        int height = rnd.Next(1, 101); // Random height between 1 and 100

        Console.WriteLine("INTERGALACTIC GAMES");
        Console.WriteLine("YOU MUST LAUNCH A SATELLITE");
        Console.WriteLine($"TO A HEIGHT OF {height}");

        for (int attempts = 1; attempts <= 8; attempts++)
        {
            double? angle = ReadNumber("ENTER ANGLE (0-90): ");
            if (angle is null) return; // No more input: give up quietly

            double? speed = ReadNumber("ENTER SPEED (0-40000): ");
            if (speed is null) return;

            double correctAngle = Math.Atan(height / 3.0) * (180 / Math.PI);
            double correctSpeed = 3000 * Math.Sqrt(height + (1.0 / height));

            double angleDeviation = angle.Value - correctAngle;
            double speedDeviation = speed.Value - correctSpeed;

            if (Math.Abs(angleDeviation) < 2 && Math.Abs(speedDeviation) < 100)
            {
                Console.WriteLine("YOU'VE DONE IT");
                Console.WriteLine("NCTV WINS-THANKS TO YOU");
                return;
            }

            if (angleDeviation < -2)
                Console.WriteLine("TOO SHALLOW");
            else if (angleDeviation > 2)
                Console.WriteLine("TOO STEEP");

            if (speedDeviation < -100)
                Console.WriteLine("TOO SLOW");
            else if (speedDeviation > 100)
                Console.WriteLine("TOO FAST");
        }

        Console.WriteLine("YOU'VE FAILED");
        Console.WriteLine("YOU'RE FIRED");
    }

    // Asks until it gets a number (with a dot as decimal point). Returns null when the input runs out.
    static double? ReadNumber(string prompt)
    {
        while (true)
        {
            Console.Write(prompt);
            string? line = Console.ReadLine();
            if (line is null) return null;
            if (double.TryParse(line.Trim(), NumberStyles.Float, CultureInfo.InvariantCulture, out double number)
                && double.IsFinite(number))
                return number;
        }
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `TargetOrbit` knows the perfect angle and speed for its height and judges each launch into a `LaunchReport`: one verdict for the aim, one for the pace. `LaunchGame` counts the eight launches, and the keyboard hides behind `IPlayerInput`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same launch.

#### Program.cs

```csharp
// Pick a seed to replay the same launch: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new LaunchGame(TargetOrbit.Random(random), new ConsoleInput());
game.Run();
```

#### LaunchGame.cs

```csharp
// The game loop: eight launches to get the satellite into orbit.
public class LaunchGame(TargetOrbit orbit, IPlayerInput input)
{
    private const int Launches = 8;

    public void Run()
    {
        Console.WriteLine("INTERGALACTIC GAMES");
        Console.WriteLine("YOU MUST LAUNCH A SATELLITE");
        Console.WriteLine($"TO A HEIGHT OF {orbit.Height}");

        for (int launch = 1; launch <= Launches; launch++)
        {
            double? angle = input.AskForNumber("ENTER ANGLE (0-90): ");
            if (angle is null) return; // No more input: give up quietly

            double? speed = input.AskForNumber("ENTER SPEED (0-40000): ");
            if (speed is null) return;

            LaunchReport report = orbit.Judge(angle.Value, speed.Value);

            if (report.IsSuccess)
            {
                Console.WriteLine("YOU'VE DONE IT");
                Console.WriteLine("NCTV WINS-THANKS TO YOU");
                return;
            }

            ShowHints(report);
        }

        Console.WriteLine("YOU'VE FAILED");
        Console.WriteLine("YOU'RE FIRED");
    }

    private static void ShowHints(LaunchReport report)
    {
        if (report.Aim == Aim.TooShallow) Console.WriteLine("TOO SHALLOW");
        if (report.Aim == Aim.TooSteep) Console.WriteLine("TOO STEEP");
        if (report.Pace == Pace.TooSlow) Console.WriteLine("TOO SLOW");
        if (report.Pace == Pace.TooFast) Console.WriteLine("TOO FAST");
    }
}
```

#### TargetOrbit.cs

```csharp
// The height the satellite must reach, and the angle and speed that get it there.
public class TargetOrbit(int height)
{
    private const double AngleTolerance = 2;
    private const double SpeedTolerance = 100;

    public int Height { get; } = height;

    public static TargetOrbit Random(Random random) => new(random.Next(1, 101));

    private double PerfectAngle => Math.Atan(Height / 3.0) * 180 / Math.PI;
    private double PerfectSpeed => 3000 * Math.Sqrt(Height + 1.0 / Height);

    public LaunchReport Judge(double angle, double speed)
    {
        double angleOff = angle - PerfectAngle;
        double speedOff = speed - PerfectSpeed;

        Aim aim = angleOff < -AngleTolerance ? Aim.TooShallow
                : angleOff > AngleTolerance ? Aim.TooSteep
                : Aim.OnTarget;

        Pace pace = speedOff < -SpeedTolerance ? Pace.TooSlow
                  : speedOff > SpeedTolerance ? Pace.TooFast
                  : Pace.OnTarget;

        return new LaunchReport(aim, pace);
    }
}
```

#### LaunchReport.cs

```csharp
// How a launch went: one verdict for the angle and one for the speed.
public record LaunchReport(Aim Aim, Pace Pace)
{
    public bool IsSuccess => Aim == Aim.OnTarget && Pace == Pace.OnTarget;
}
```

#### Aim.cs

```csharp
public enum Aim
{
    OnTarget,
    TooShallow,
    TooSteep,
}
```

#### Pace.cs

```csharp
public enum Pace
{
    OnTarget,
    TooSlow,
    TooFast,
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "give me a number". Where it comes from
// (keyboard, test, a nervous launch engineer) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    double? AskForNumber(string prompt);
}
```

#### ConsoleInput.cs

```csharp
using System.Globalization;

public class ConsoleInput : IPlayerInput
{
    public double? AskForNumber(string prompt)
    {
        while (true)
        {
            Console.Write(prompt);
            string? answer = Console.ReadLine();

            if (answer is null)
                return null;

            // A dot is the decimal point, whatever the computer's language settings say
            if (double.TryParse(answer.Trim(), NumberStyles.Float, CultureInfo.InvariantCulture, out double number)
                && double.IsFinite(number))
                return number;
        }
    }
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import math
import random


def read_number(prompt):
    """Asks until it gets a number. Returns None when the input runs out."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            number = float(line.strip())
        except ValueError:
            continue
        if math.isfinite(number):
            return number


def main():
    height = random.randint(1, 100)  # Random height between 1 and 100

    print("INTERGALACTIC GAMES")
    print("YOU MUST LAUNCH A SATELLITE")
    print(f"TO A HEIGHT OF {height}")

    for attempt in range(1, 9):
        angle = read_number("ENTER ANGLE (0-90): ")
        if angle is None:
            return  # No more input: give up quietly

        speed = read_number("ENTER SPEED (0-40000): ")
        if speed is None:
            return

        correct_angle = math.atan(height / 3.0) * (180 / math.pi)
        correct_speed = 3000 * math.sqrt(height + (1.0 / height))

        angle_deviation = angle - correct_angle
        speed_deviation = speed - correct_speed

        if abs(angle_deviation) < 2 and abs(speed_deviation) < 100:
            print("YOU'VE DONE IT")
            print("NCTV WINS-THANKS TO YOU")
            return

        if angle_deviation < -2:
            print("TOO SHALLOW")
        elif angle_deviation > 2:
            print("TOO STEEP")

        if speed_deviation < -100:
            print("TOO SLOW")
        elif speed_deviation > 100:
            print("TOO FAST")

    print("YOU'VE FAILED")
    print("YOU'RE FIRED")


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class IntergalacticGames {
    private static final Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        Random rnd = new Random();
        int height = rnd.nextInt(100) + 1; // Random height between 1 and 100

        System.out.println("INTERGALACTIC GAMES");
        System.out.println("YOU MUST LAUNCH A SATELLITE");
        System.out.println("TO A HEIGHT OF " + height);

        for (int attempts = 1; attempts <= 8; attempts++) {
            Double angle = readNumber("ENTER ANGLE (0-90): ");
            if (angle == null) return; // No more input: give up quietly

            Double speed = readNumber("ENTER SPEED (0-40000): ");
            if (speed == null) return;

            double correctAngle = Math.atan(height / 3.0) * (180 / Math.PI);
            double correctSpeed = 3000 * Math.sqrt(height + (1.0 / height));

            double angleDeviation = angle - correctAngle;
            double speedDeviation = speed - correctSpeed;

            if (Math.abs(angleDeviation) < 2 && Math.abs(speedDeviation) < 100) {
                System.out.println("YOU'VE DONE IT");
                System.out.println("NCTV WINS-THANKS TO YOU");
                return;
            }

            if (angleDeviation < -2) {
                System.out.println("TOO SHALLOW");
            } else if (angleDeviation > 2) {
                System.out.println("TOO STEEP");
            }

            if (speedDeviation < -100) {
                System.out.println("TOO SLOW");
            } else if (speedDeviation > 100) {
                System.out.println("TOO FAST");
            }
        }

        System.out.println("YOU'VE FAILED");
        System.out.println("YOU'RE FIRED");
    }

    // Asks until it gets a number. Returns null when the input runs out.
    private static Double readNumber(String prompt) {
        while (true) {
            System.out.print(prompt);
            System.out.flush();
            if (!scanner.hasNextLine()) return null;
            try {
                double number = Double.parseDouble(scanner.nextLine().trim());
                if (Double.isFinite(number)) return number;
            } catch (NumberFormatException e) {
                // Not a number: ask again
            }
        }
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same launch.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same launch: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        LaunchGame game = new LaunchGame(TargetOrbit.random(random), new ConsoleInput());
        game.run();
    }
}
```

#### LaunchGame.java

```java
import java.util.OptionalDouble;

// The game loop: eight launches to get the satellite into orbit.
public class LaunchGame {
    private static final int LAUNCHES = 8;

    private final TargetOrbit orbit;
    private final PlayerInput input;

    public LaunchGame(TargetOrbit orbit, PlayerInput input) {
        this.orbit = orbit;
        this.input = input;
    }

    public void run() {
        System.out.println("INTERGALACTIC GAMES");
        System.out.println("YOU MUST LAUNCH A SATELLITE");
        System.out.println("TO A HEIGHT OF " + orbit.height());

        for (int launch = 1; launch <= LAUNCHES; launch++) {
            OptionalDouble angle = input.askForNumber("ENTER ANGLE (0-90): ");
            if (angle.isEmpty()) return; // No more input: give up quietly

            OptionalDouble speed = input.askForNumber("ENTER SPEED (0-40000): ");
            if (speed.isEmpty()) return;

            LaunchReport report = orbit.judge(angle.getAsDouble(), speed.getAsDouble());

            if (report.isSuccess()) {
                System.out.println("YOU'VE DONE IT");
                System.out.println("NCTV WINS-THANKS TO YOU");
                return;
            }

            showHints(report);
        }

        System.out.println("YOU'VE FAILED");
        System.out.println("YOU'RE FIRED");
    }

    private static void showHints(LaunchReport report) {
        if (report.aim() == Aim.TOO_SHALLOW) System.out.println("TOO SHALLOW");
        if (report.aim() == Aim.TOO_STEEP) System.out.println("TOO STEEP");
        if (report.pace() == Pace.TOO_SLOW) System.out.println("TOO SLOW");
        if (report.pace() == Pace.TOO_FAST) System.out.println("TOO FAST");
    }
}
```

#### TargetOrbit.java

```java
import java.util.Random;

// The height the satellite must reach, and the angle and speed that get it there.
public class TargetOrbit {
    private static final double ANGLE_TOLERANCE = 2;
    private static final double SPEED_TOLERANCE = 100;

    private final int height;

    public TargetOrbit(int height) {
        this.height = height;
    }

    public static TargetOrbit random(Random random) {
        return new TargetOrbit(random.nextInt(100) + 1);
    }

    public int height() {
        return height;
    }

    private double perfectAngle() {
        return Math.atan(height / 3.0) * 180 / Math.PI;
    }

    private double perfectSpeed() {
        return 3000 * Math.sqrt(height + 1.0 / height);
    }

    public LaunchReport judge(double angle, double speed) {
        double angleOff = angle - perfectAngle();
        double speedOff = speed - perfectSpeed();

        Aim aim = angleOff < -ANGLE_TOLERANCE ? Aim.TOO_SHALLOW
                : angleOff > ANGLE_TOLERANCE ? Aim.TOO_STEEP
                : Aim.ON_TARGET;

        Pace pace = speedOff < -SPEED_TOLERANCE ? Pace.TOO_SLOW
                : speedOff > SPEED_TOLERANCE ? Pace.TOO_FAST
                : Pace.ON_TARGET;

        return new LaunchReport(aim, pace);
    }
}
```

#### LaunchReport.java

```java
// How a launch went: one verdict for the angle and one for the speed.
public record LaunchReport(Aim aim, Pace pace) {
    public boolean isSuccess() {
        return aim == Aim.ON_TARGET && pace == Pace.ON_TARGET;
    }
}
```

#### Aim.java

```java
public enum Aim {
    ON_TARGET,
    TOO_SHALLOW,
    TOO_STEEP
}
```

#### Pace.java

```java
public enum Pace {
    ON_TARGET,
    TOO_SLOW,
    TOO_FAST
}
```

#### PlayerInput.java

```java
import java.util.OptionalDouble;

// The game only needs "give me a number". Where it comes from
// (keyboard, test, a nervous launch engineer) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    OptionalDouble askForNumber(String prompt);
}
```

#### ConsoleInput.java

```java
import java.util.OptionalDouble;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public OptionalDouble askForNumber(String prompt) {
        while (true) {
            System.out.print(prompt);
            System.out.flush();

            if (!scanner.hasNextLine())
                return OptionalDouble.empty();

            try {
                double number = Double.parseDouble(scanner.nextLine().trim());
                if (Double.isFinite(number))
                    return OptionalDouble.of(number);
            } catch (NumberFormatException e) {
                // Not a number: ask again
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
#include <string>
#include <optional>
#include <cmath>
#include <cstdlib>
#include <ctime>

using namespace std;

// Asks until it gets a number. Returns nothing when the input runs out.
optional<double> readNumber(const string& prompt) {
    string line;
    while (true) {
        cout << prompt << flush;
        if (!getline(cin, line)) return nullopt;
        try {
            size_t used = 0;
            double number = stod(line, &used);
            if (line.find_first_not_of(" \t\r", used) == string::npos && isfinite(number)) return number;
        } catch (const exception&) {
            // Not a number: ask again
        }
    }
}

int main() {
    srand(time(0));
    int height = rand() % 100 + 1; // Random height between 1 and 100

    cout << "INTERGALACTIC GAMES" << endl;
    cout << "YOU MUST LAUNCH A SATELLITE" << endl;
    cout << "TO A HEIGHT OF " << height << endl;

    for (int attempts = 1; attempts <= 8; attempts++) {
        optional<double> angle = readNumber("ENTER ANGLE (0-90): ");
        if (!angle) return 0; // No more input: give up quietly

        optional<double> speed = readNumber("ENTER SPEED (0-40000): ");
        if (!speed) return 0;

        double correctAngle = atan(height / 3.0) * (180 / M_PI);
        double correctSpeed = 3000 * sqrt(height + (1.0 / height));

        double angleDeviation = *angle - correctAngle;
        double speedDeviation = *speed - correctSpeed;

        if (fabs(angleDeviation) < 2 && fabs(speedDeviation) < 100) {
            cout << "YOU'VE DONE IT" << endl;
            cout << "NCTV WINS-THANKS TO YOU" << endl;
            return 0;
        }

        if (angleDeviation < -2) {
            cout << "TOO SHALLOW" << endl;
        } else if (angleDeviation > 2) {
            cout << "TOO STEEP" << endl;
        }

        if (speedDeviation < -100) {
            cout << "TOO SLOW" << endl;
        } else if (speedDeviation > 100) {
            cout << "TOO FAST" << endl;
        }
    }

    cout << "YOU'VE FAILED" << endl;
    cout << "YOU'RE FIRED" << endl;

    return 0;
}
```

</details>

## Explanation

This game simulates launching a satellite by guessing the correct angle and speed. The program compares the player's inputs with the calculated ideal values and provides feedback. The player has up to 8 attempts to achieve a successful launch.

The perfect angle is `ATN(H/3)` converted to degrees, and the perfect speed is `3000*SQR(H+1/H)`. You need to be within 2 degrees and 100 units of speed.

**A bug in the book:** line 120 jumps to `GOTO 200` on a successful launch, but line 200 is `STOP`. On a real ZX81 the program just stops, and the winning message on lines 210–220 never shows. The listing above is kept exactly as printed. The modern versions show the message, which is clearly what the book meant (line 120 should say `GOTO 210`).

## Challenges

1. **Bonus Points**: Add a scoring system that rewards fewer attempts.
2. **Replayability**: Modify the game to allow restarting after a win.
3. **Difficulty Levels**: Introduce variable target heights for added challenge.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spacegames](./).
