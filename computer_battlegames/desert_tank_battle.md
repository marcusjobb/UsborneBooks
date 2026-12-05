# Desert Tank Battle

**Book**: _[Computer Battlegames](https://drive.google.com/file/d/0Bxv0SsvibDMTVUExUjFhTURCSU0/view?usp=sharing&resourcekey=0-v2liG0G60g8b7DXjJtDBXg)_   
**Author**:  [Usborne Publishing](https://usborne.com/)    
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

The last major stronghold of Robot forces outside the U.R.S. (United Robot States) is hidden in ancient castle ruins in the middle of the desert. A fleet of desert hovertanks has been sent to destroy it, and you are the commander. Your tank controls the five remaining missiles.

You must carefully assess the direction and elevation before launching each missile. The computer will ask for a direction angle between -90° (extreme left) and +90° (extreme right) and an elevation angle between 0° (along the ground) and 90° (straight up). The elevation determines the distance the missile will travel. Your mission is to destroy the robot stronghold in five attempts.

## Pseudocode

```plaintext
START
PRINT "DESERT TANK BATTLE"
SET target direction (T) to a random value between -90 and +90
SET target distance (D) to a random value between 0 and 1
FOR 5 attempts:
    PROMPT "DIRECTION (-90 TO 90) ?"
    INPUT direction (T1)
    PROMPT "ELEVATION (0 TO 90) ?"
    INPUT elevation (B)

    CALCULATE missile distance (D1) as SIN(2 * (B / 180 * PI))

    IF absolute difference between T1 and T < 2 AND
       absolute difference between D1 and D < 0.05 THEN
        PRINT "*KABOOOMMM*"
        PRINT "YOU'VE DONE IT"
        END GAME
    ELSE
        PRINT "MISSILE LANDED "
        IF T1 < T THEN PRINT "TO THE LEFT "
        IF T1 > T THEN PRINT "TO THE RIGHT "
        IF distance is off by more than 0.05 AND T1 <> T THEN PRINT "AND "
        IF D - D1 > 0.05 THEN PRINT "NOT FAR ENOUGH"
        IF D1 - D > 0.05 THEN PRINT "TOO FAR"
    END IF

PRINT "DISASTER - YOU FAILED"
PRINT "RETREAT IN DISGRACE"
END
```

## Flowchart

```mermaid
graph TD
    Start --> Display[Display 'DESERT TANK BATTLE']
    Display --> InitTarget[Set random direction and distance for target]
    InitTarget --> Attempts[Loop for 5 attempts]
    Attempts --> GetInput[Prompt for direction and elevation input]
    GetInput --> Calculate[Calculate missile distance using elevation]
    Calculate --> CheckHit[Check if direction and distance match target]
    CheckHit -->|Hit| Success[Display '*KABOOOMMM*' and 'YOU'VE DONE IT']
    CheckHit -->|Miss| Feedback[Give feedback: left, right, too far, not far enough]
    Feedback --> Attempts
    Attempts -->|Out of tries| Failure[Display 'DISASTER - YOU FAILED']
    Success --> End[End]
    Failure --> End
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 PRINT "DESERT TANK BATTLE"
20 LET T=INT(RND*181)-90
30 LET D=RND
40 FOR G=1 TO 5
50 PRINT "DIRECTION (-90 TO 90) ?"
60 INPUT T1
70 PRINT "ELEVATION (0 TO 90) ?"
80 INPUT B
90 LET D1=SIN(2*(B/180*3.1416))
100 IF ABS(T-T1)<2 AND ABS(D-D1)<.05 THEN GOTO 220
110 PRINT "MISSILE LANDED ";
120 IF T1<T THEN PRINT "TO THE LEFT ";
130 IF T1>T THEN PRINT "TO THE RIGHT ";
140 IF ABS(D1-D)>.05 AND T1<>T THEN PRINT "AND ";
150 IF D-D1>.05 THEN PRINT "NOT FAR ENOUGH";
160 IF D1-D>.05 THEN PRINT "TOO FAR";
170 PRINT
180 NEXT G
190 PRINT "DISASTER - YOU FAILED"
200 PRINT "RETREAT IN DISGRACE"
210 STOP
220 PRINT "*KABOOOMMM*"
230 PRINT "YOU'VE DONE IT"
240 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;

class DesertTankBattle
{
    static void Main()
    {
        Console.WriteLine("DESERT TANK BATTLE");
        Random random = new Random();
        int targetDirection = random.Next(-90, 91); // The castle's direction
        double targetDistance = random.NextDouble(); // The castle's distance, 0 to 1

        for (int shot = 1; shot <= 5; shot++)
        {
            int? direction = AskForNumber("DIRECTION (-90 TO 90) ?", -90, 90);
            if (direction is null) return; // No more input: give up quietly

            int? elevation = AskForNumber("ELEVATION (0 TO 90) ?", 0, 90);
            if (elevation is null) return;

            // How far the missile flies: furthest at 45 degrees
            double distance = Math.Sin(2 * (elevation.Value / 180.0 * Math.PI));

            if (Math.Abs(targetDirection - direction.Value) < 2 &&
                Math.Abs(targetDistance - distance) < 0.05)
            {
                Console.WriteLine("*KABOOOMMM*");
                Console.WriteLine("YOU'VE DONE IT");
                return;
            }

            Console.Write("MISSILE LANDED ");
            if (direction < targetDirection) Console.Write("TO THE LEFT ");
            if (direction > targetDirection) Console.Write("TO THE RIGHT ");
            if (Math.Abs(distance - targetDistance) > 0.05 && direction != targetDirection) Console.Write("AND ");
            if (targetDistance - distance > 0.05) Console.Write("NOT FAR ENOUGH");
            if (distance - targetDistance > 0.05) Console.Write("TOO FAR");
            Console.WriteLine();
            Console.WriteLine();
        }

        Console.WriteLine("DISASTER - YOU FAILED");
        Console.WriteLine("RETREAT IN DISGRACE");
    }

    // Asks until it gets a whole number in range. Returns null when there is no more input.
    static int? AskForNumber(string question, int min, int max)
    {
        while (true)
        {
            Console.WriteLine(question);
            string? line = Console.ReadLine();
            if (line is null) return null;

            if (int.TryParse(line, out int number) && number >= min && number <= max)
                return number;
        }
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. A `Shot` knows how far it flies, the `Castle` keeps its position secret and only hands back a `ShotReport`, and the report knows how to say where the missile landed. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same castle.

#### Program.cs

```csharp
// Pick a seed to replay the same castle: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new TankBattleGame(Castle.Hidden(random), new ConsoleInput());
game.Run();
```

#### TankBattleGame.cs

```csharp
// The game loop: five missiles to hit the castle.
public class TankBattleGame(Castle castle, IPlayerInput input)
{
    private const int Missiles = 5;

    public void Run()
    {
        Console.WriteLine("DESERT TANK BATTLE");

        for (int missile = 1; missile <= Missiles; missile++)
        {
            int? direction = input.AskForNumber("DIRECTION (-90 TO 90) ?", -90, 90);
            if (direction is null) return; // No more input: give up quietly

            int? elevation = input.AskForNumber("ELEVATION (0 TO 90) ?", 0, 90);
            if (elevation is null) return;

            ShotReport report = castle.Inspect(new Shot(direction.Value, elevation.Value));

            if (report.IsHit)
            {
                Console.WriteLine("*KABOOOMMM*");
                Console.WriteLine("YOU'VE DONE IT");
                return;
            }

            Console.WriteLine(report);
            Console.WriteLine();
        }

        Console.WriteLine("DISASTER - YOU FAILED");
        Console.WriteLine("RETREAT IN DISGRACE");
    }
}
```

#### Castle.cs

```csharp
// The robots' castle: a secret direction and distance, and the only one
// who knows where a missile landed compared to it.
public class Castle
{
    private const int DirectionTolerance = 2;
    private const double DistanceTolerance = 0.05;

    private readonly int direction;   // -90 to 90 degrees
    private readonly double distance; // 0 to 1

    private Castle(int direction, double distance)
    {
        this.direction = direction;
        this.distance = distance;
    }

    public static Castle Hidden(Random random) => new(random.Next(-90, 91), random.NextDouble());

    public ShotReport Inspect(Shot shot)
    {
        bool hit = Math.Abs(direction - shot.Direction) < DirectionTolerance
                   && Math.Abs(distance - shot.Distance) < DistanceTolerance;

        Side side = shot.Direction < direction ? Side.Left
                  : shot.Direction > direction ? Side.Right
                  : Side.Straight;

        Range range = distance - shot.Distance > DistanceTolerance ? Range.Short
                    : shot.Distance - distance > DistanceTolerance ? Range.Long
                    : Range.Right;

        return new ShotReport(hit, side, range);
    }
}
```

#### Shot.cs

```csharp
// One missile: where you aimed it, and how far that makes it fly.
public record Shot(int Direction, int Elevation)
{
    // Furthest at 45 degrees, nowhere at 0 or 90
    public double Distance => Math.Sin(2 * (Elevation / 180.0 * Math.PI));
}
```

#### ShotReport.cs

```csharp
public enum Side { Left, Straight, Right }

public enum Range { Short, Right, Long }

// Where the missile landed, and how to say it the way the 1982 radio operator did.
public record ShotReport(bool IsHit, Side Side, Range Range)
{
    public override string ToString()
    {
        string report = "MISSILE LANDED ";
        if (Side == Side.Left) report += "TO THE LEFT ";
        if (Side == Side.Right) report += "TO THE RIGHT ";
        if (Range != Range.Right && Side != Side.Straight) report += "AND ";
        if (Range == Range.Short) report += "NOT FAR ENOUGH";
        if (Range == Range.Long) report += "TOO FAR";
        return report;
    }
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "give me a number in this range". Where it comes from
// (keyboard, test, a tank commander with a calculator) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    int? AskForNumber(string question, int min, int max);
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public int? AskForNumber(string question, int min, int max)
    {
        while (true)
        {
            Console.WriteLine(question);
            string? answer = Console.ReadLine();
            if (answer is null)
                return null;

            if (int.TryParse(answer, out int number) && number >= min && number <= max)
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


def ask_for_number(question, low, high):
    """Asks until it gets a whole number in range. Returns None when there is no more input."""
    while True:
        try:
            answer = input(question + "\n")
        except EOFError:
            return None
        try:
            number = int(answer)
        except ValueError:
            continue
        if low <= number <= high:
            return number


def main():
    print("DESERT TANK BATTLE")

    target_direction = random.randint(-90, 90)  # The castle's direction
    target_distance = random.random()  # The castle's distance, 0 to 1

    for shot in range(5):
        direction = ask_for_number("DIRECTION (-90 TO 90) ?", -90, 90)
        if direction is None:
            return  # No more input: give up quietly

        elevation = ask_for_number("ELEVATION (0 TO 90) ?", 0, 90)
        if elevation is None:
            return

        # How far the missile flies: furthest at 45 degrees
        distance = math.sin(2 * (elevation / 180 * math.pi))

        if abs(target_direction - direction) < 2 and abs(target_distance - distance) < 0.05:
            print("*KABOOOMMM*")
            print("YOU'VE DONE IT")
            return

        report = "MISSILE LANDED "
        if direction < target_direction:
            report += "TO THE LEFT "
        if direction > target_direction:
            report += "TO THE RIGHT "
        if abs(distance - target_distance) > 0.05 and direction != target_direction:
            report += "AND "
        if target_distance - distance > 0.05:
            report += "NOT FAR ENOUGH"
        if distance - target_distance > 0.05:
            report += "TOO FAR"
        print(report)
        print()

    print("DISASTER - YOU FAILED")
    print("RETREAT IN DISGRACE")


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

public class DesertTankBattle {
    private static final Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        System.out.println("DESERT TANK BATTLE");
        Random random = new Random();
        int targetDirection = random.nextInt(181) - 90; // The castle's direction
        double targetDistance = random.nextDouble(); // The castle's distance, 0 to 1

        for (int shot = 1; shot <= 5; shot++) {
            Integer direction = askForNumber("DIRECTION (-90 TO 90) ?", -90, 90);
            if (direction == null) return; // No more input: give up quietly

            Integer elevation = askForNumber("ELEVATION (0 TO 90) ?", 0, 90);
            if (elevation == null) return;

            // How far the missile flies: furthest at 45 degrees
            double distance = Math.sin(2 * (elevation / 180.0 * Math.PI));

            if (Math.abs(targetDirection - direction) < 2 &&
                    Math.abs(targetDistance - distance) < 0.05) {
                System.out.println("*KABOOOMMM*");
                System.out.println("YOU'VE DONE IT");
                return;
            }

            System.out.print("MISSILE LANDED ");
            if (direction < targetDirection) System.out.print("TO THE LEFT ");
            if (direction > targetDirection) System.out.print("TO THE RIGHT ");
            if (Math.abs(distance - targetDistance) > 0.05 && direction != targetDirection) System.out.print("AND ");
            if (targetDistance - distance > 0.05) System.out.print("NOT FAR ENOUGH");
            if (distance - targetDistance > 0.05) System.out.print("TOO FAR");
            System.out.println();
            System.out.println();
        }

        System.out.println("DISASTER - YOU FAILED");
        System.out.println("RETREAT IN DISGRACE");
    }

    // Asks until it gets a whole number in range. Returns null when there is no more input.
    private static Integer askForNumber(String question, int min, int max) {
        while (true) {
            System.out.println(question);
            if (!scanner.hasNextLine()) return null;

            try {
                int number = Integer.parseInt(scanner.nextLine().trim());
                if (number >= min && number <= max) return number;
            } catch (NumberFormatException ignored) {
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

The same design as the C# OOP version, one class per file. Java wants each public type in its own file, so `Side` and `Range` get files of their own. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same castle.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same castle: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        TankBattleGame game = new TankBattleGame(Castle.hidden(random), new ConsoleInput());
        game.run();
    }
}
```

#### TankBattleGame.java

```java
import java.util.OptionalInt;

// The game loop: five missiles to hit the castle.
public class TankBattleGame {
    private static final int MISSILES = 5;

    private final Castle castle;
    private final PlayerInput input;

    public TankBattleGame(Castle castle, PlayerInput input) {
        this.castle = castle;
        this.input = input;
    }

    public void run() {
        System.out.println("DESERT TANK BATTLE");

        for (int missile = 1; missile <= MISSILES; missile++) {
            OptionalInt direction = input.askForNumber("DIRECTION (-90 TO 90) ?", -90, 90);
            if (direction.isEmpty()) return; // No more input: give up quietly

            OptionalInt elevation = input.askForNumber("ELEVATION (0 TO 90) ?", 0, 90);
            if (elevation.isEmpty()) return;

            ShotReport report = castle.inspect(new Shot(direction.getAsInt(), elevation.getAsInt()));

            if (report.isHit()) {
                System.out.println("*KABOOOMMM*");
                System.out.println("YOU'VE DONE IT");
                return;
            }

            System.out.println(report);
            System.out.println();
        }

        System.out.println("DISASTER - YOU FAILED");
        System.out.println("RETREAT IN DISGRACE");
    }
}
```

#### Castle.java

```java
import java.util.Random;

// The robots' castle: a secret direction and distance, and the only one
// who knows where a missile landed compared to it.
public class Castle {
    private static final int DIRECTION_TOLERANCE = 2;
    private static final double DISTANCE_TOLERANCE = 0.05;

    private final int direction;   // -90 to 90 degrees
    private final double distance; // 0 to 1

    private Castle(int direction, double distance) {
        this.direction = direction;
        this.distance = distance;
    }

    public static Castle hidden(Random random) {
        return new Castle(random.nextInt(181) - 90, random.nextDouble());
    }

    public ShotReport inspect(Shot shot) {
        boolean hit = Math.abs(direction - shot.direction()) < DIRECTION_TOLERANCE
                && Math.abs(distance - shot.distance()) < DISTANCE_TOLERANCE;

        Side side = shot.direction() < direction ? Side.LEFT
                : shot.direction() > direction ? Side.RIGHT
                : Side.STRAIGHT;

        Range range = distance - shot.distance() > DISTANCE_TOLERANCE ? Range.SHORT
                : shot.distance() - distance > DISTANCE_TOLERANCE ? Range.LONG
                : Range.RIGHT;

        return new ShotReport(hit, side, range);
    }
}
```

#### Shot.java

```java
// One missile: where you aimed it, and how far that makes it fly.
public record Shot(int direction, int elevation) {
    // Furthest at 45 degrees, nowhere at 0 or 90
    public double distance() {
        return Math.sin(2 * (elevation / 180.0 * Math.PI));
    }
}
```

#### ShotReport.java

```java
// Where the missile landed, and how to say it the way the 1982 radio operator did.
public record ShotReport(boolean isHit, Side side, Range range) {
    @Override
    public String toString() {
        String report = "MISSILE LANDED ";
        if (side == Side.LEFT) report += "TO THE LEFT ";
        if (side == Side.RIGHT) report += "TO THE RIGHT ";
        if (range != Range.RIGHT && side != Side.STRAIGHT) report += "AND ";
        if (range == Range.SHORT) report += "NOT FAR ENOUGH";
        if (range == Range.LONG) report += "TOO FAR";
        return report;
    }
}
```

#### Side.java

```java
public enum Side { LEFT, STRAIGHT, RIGHT }
```

#### Range.java

```java
public enum Range { SHORT, RIGHT, LONG }
```

#### PlayerInput.java

```java
import java.util.OptionalInt;

// The game only needs "give me a number in this range". Where it comes from
// (keyboard, test, a tank commander with a calculator) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    OptionalInt askForNumber(String question, int min, int max);
}
```

#### ConsoleInput.java

```java
import java.util.OptionalInt;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public OptionalInt askForNumber(String question, int min, int max) {
        while (true) {
            System.out.println(question);
            if (!scanner.hasNextLine())
                return OptionalInt.empty();

            try {
                int number = Integer.parseInt(scanner.nextLine().trim());
                if (number >= min && number <= max)
                    return OptionalInt.of(number);
            } catch (NumberFormatException ignored) {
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
#include <cmath>
#include <cstdlib>
#include <ctime>
#include <optional>

// Asks until it gets a whole number in range. Empty when there is no more input.
std::optional<int> askForNumber(const std::string& question, int min, int max) {
    while (true) {
        std::cout << question << std::endl;
        std::string line;
        if (!std::getline(std::cin, line)) return std::nullopt;

        try {
            int number = std::stoi(line);
            if (number >= min && number <= max) return number;
        } catch (...) {
            // Not a number: ask again
        }
    }
}

int main() {
    std::cout << "DESERT TANK BATTLE" << std::endl;
    srand(time(0));
    int targetDirection = rand() % 181 - 90; // The castle's direction
    double targetDistance = (double)rand() / RAND_MAX; // The castle's distance, 0 to 1
    const double pi = std::acos(-1.0);

    for (int shot = 1; shot <= 5; shot++) {
        std::optional<int> direction = askForNumber("DIRECTION (-90 TO 90) ?", -90, 90);
        if (!direction) return 0; // No more input: give up quietly

        std::optional<int> elevation = askForNumber("ELEVATION (0 TO 90) ?", 0, 90);
        if (!elevation) return 0;

        // How far the missile flies: furthest at 45 degrees
        double distance = std::sin(2 * (*elevation / 180.0 * pi));

        if (std::abs(targetDirection - *direction) < 2 &&
            std::abs(targetDistance - distance) < 0.05) {
            std::cout << "*KABOOOMMM*" << std::endl;
            std::cout << "YOU'VE DONE IT" << std::endl;
            return 0;
        }

        std::cout << "MISSILE LANDED ";
        if (*direction < targetDirection) std::cout << "TO THE LEFT ";
        if (*direction > targetDirection) std::cout << "TO THE RIGHT ";
        if (std::abs(distance - targetDistance) > 0.05 && *direction != targetDirection) std::cout << "AND ";
        if (targetDistance - distance > 0.05) std::cout << "NOT FAR ENOUGH";
        if (distance - targetDistance > 0.05) std::cout << "TOO FAR";
        std::cout << "\n" << std::endl;
    }

    std::cout << "DISASTER - YOU FAILED" << std::endl;
    std::cout << "RETREAT IN DISGRACE" << std::endl;
    return 0;
}
```

</details>

## Explanation

In "Desert Tank Battle," the player commands a tank with five missiles to destroy a robot fortress. The player must input the direction (-90 to 90) and elevation (0 to 90) for each missile. The game uses trigonometry to calculate the missile's distance and checks if it matches the target within a small margin of error. Success or failure is displayed after each attempt, and the game ends with either victory or defeat.

## Challenges

1. **Increase Difficulty**: Reduce the allowed margin of error for direction and distance.
2. **Add Features**: Introduce wind effects or obstacles that alter the missile's trajectory.
3. **Customize**: Allow the player to choose the number of attempts.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Battlegames](./).
