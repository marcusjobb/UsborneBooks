# Trip into the Future

**Book**: _[Computer Spacegames](https://drive.google.com/file/d/0Bxv0SsvibDMTNlMwTi1PTlVxc2M/view?resourcekey=0-kaU6eyAmIVhT3_H8RkHfHA)_  

**Author**: [Usborne Publishing](https://usborne.com/)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

Imagine you are in a spaceship traveling nearly as fast as light. Strangely, time is passing more slowly inside your spaceship than outside. So, having set off on a long, fast space trip, you can return to Earth further in the future than the clocks inside your ship indicate.

In this game, the computer tells you how many years must elapse on Earth before you return. You then decide the length of your trip (in light years) and the speed of your ship (as a fraction of the speed of light) to achieve this. Be careful not to travel too far or too slowly, or you will die of old age on the way.

## Pseudocode

```plaintext
START
    CLEAR THE SCREEN
    PRINT "TRIP INTO THE FUTURE" // ZX-81 remains in CAPS
    GENERATE RANDOM YEARS IN THE FUTURE (25-124)
    PRINT THE YEARS IN THE FUTURE
    PROMPT FOR SHIP SPEED (0-1)
    IF SPEED IS NOT BETWEEN 0 AND 1, ASK AGAIN
    PROMPT FOR TRIP DISTANCE (LIGHT YEARS)
    CALCULATE TIME INSIDE THE SHIP (T1)
    CALCULATE TIME OUTSIDE THE SHIP (T2)
    PRINT TIMES (T1 AND T2)
    CHECK IF T1 > 50
        IF TRUE, PRINT "YOU DIED ON THE WAY" AND END
    CHECK IF |T - T2| <= 5
        IF TRUE, PRINT "YOU ARRIVED ON TIME"
        ELSE PRINT "NOT EVEN CLOSE"
END
```

## Flowchart

```mermaid
graph TD
    A[START] --> B[Clear the screen]
    B --> C[PRINT TRIP INTO THE FUTURE]
    C --> D[Generate random years in the future 25-124]
    D --> E[Print the years in the future]
    E --> F[Prompt for ship speed 0-1]
    F --> G[Validate speed input]
    G -->|Valid| H[Prompt for trip distance light-years]
    G -->|Invalid| F
    H --> I[Calculate time inside the ship T1]
    I --> J[Calculate time outside the ship T2]
    J --> K[Print T1 and T2]
    K --> L[Check if T1 > 50]
    L -->|Yes| M[PRINT YOU DIED ON THE WAY]
    L -->|No| N[CHECK IF T - T2 is within 5 years]
    N -->|Yes| O[Print YOU ARRIVED ON TIME]
    N -->|No| P[Print NOT EVEN CLOSE]
    M --> Q[END]
    O --> Q
    P --> Q
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 CLS
20 PRINT "TRIP INTO THE FUTURE"
30 LET T=INT(RND*100+25)
40 PRINT "YOU WISH TO RETURN ";T
50 PRINT "YEARS IN THE FUTURE."
60 PRINT
70 PRINT "SPEED OF SHIP (0-1)"
80 INPUT V
90 IF V>=1 OR V<=0 THEN GOTO 70
100 PRINT "DISTANCE OF TRIP"
110 INPUT D
120 LET T1=D/V
130 LET T2=T1/SQR(1-V*V)
140 PRINT "YOU TOOK ";T1;"YEARS"
150 PRINT "AND ARRIVED ";T2;"YEARS"
160 PRINT "IN THE FUTURE."
170 IF T1>50 THEN GOTO 210
180 IF ABS(T-T2)<=5 THEN PRINT "YOU ARRIVED ON TIME"
190 IF ABS(T-T2)>5 THEN PRINT "NOT EVEN CLOSE"
200 STOP
210 PRINT "YOU DIED ON THE WAY"
220 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Globalization;

class TripIntoTheFuture
{
    static void Main()
    {
        Console.WriteLine("TRIP INTO THE FUTURE");

        Random random = new Random();
        int target = random.Next(25, 125); // T: 25-124 years
        Console.WriteLine($"YOU WISH TO RETURN {target}");
        Console.WriteLine("YEARS IN THE FUTURE.");
        Console.WriteLine();

        double speed; // V, as a fraction of the speed of light
        do
        {
            Console.WriteLine("SPEED OF SHIP (0-1)");
            double? answer = ReadNumber();
            if (answer is null) return; // No more input: give up quietly
            speed = answer.Value;
        } while (!(speed > 0 && speed < 1));

        double? distance;
        do
        {
            Console.WriteLine("DISTANCE OF TRIP");
            distance = ReadNumber();
            if (distance is null) return;
        } while (double.IsNaN(distance.Value));

        double timeInside = distance.Value / speed;                         // T1
        double timeOutside = timeInside / Math.Sqrt(1 - speed * speed);    // T2

        Console.WriteLine($"YOU TOOK {timeInside:F2} YEARS");
        Console.WriteLine($"AND ARRIVED {timeOutside:F2} YEARS");
        Console.WriteLine("IN THE FUTURE.");

        if (timeInside > 50)
            Console.WriteLine("YOU DIED ON THE WAY");
        else if (Math.Abs(target - timeOutside) <= 5)
            Console.WriteLine("YOU ARRIVED ON TIME");
        else
            Console.WriteLine("NOT EVEN CLOSE");
    }

    // Returns null when there is no more input, NaN when the line isn't a number
    static double? ReadNumber()
    {
        string? line = Console.ReadLine();
        if (line is null) return null;

        bool ok = double.TryParse(line.Trim(), NumberStyles.Float, CultureInfo.InvariantCulture, out double number);
        return ok && double.IsFinite(number) ? number : double.NaN;
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. A `Trip` knows the physics (time runs slower inside the ship), a `Mission` knows the target and the rules for winning, and `FutureTripGame` asks the questions and tells you how it went. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same mission.

#### Program.cs

```csharp
// Pick a seed to replay the same mission: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new FutureTripGame(Mission.Random(random), new ConsoleInput());
game.Run();
```

#### FutureTripGame.cs

```csharp
// The game: get your mission, choose speed and distance, see where you end up.
public class FutureTripGame(Mission mission, IPlayerInput input)
{
    public void Run()
    {
        Console.WriteLine("TRIP INTO THE FUTURE");
        Console.WriteLine($"YOU WISH TO RETURN {mission.TargetYears}");
        Console.WriteLine("YEARS IN THE FUTURE.");
        Console.WriteLine();

        double? speed = input.AskForSpeed();
        if (speed is null) return; // No more input: give up quietly

        double? distance = input.AskForDistance();
        if (distance is null) return;

        var trip = new Trip(speed.Value, distance.Value);

        Console.WriteLine($"YOU TOOK {trip.YearsInsideShip:F2} YEARS");
        Console.WriteLine($"AND ARRIVED {trip.YearsOnEarth:F2} YEARS");
        Console.WriteLine("IN THE FUTURE.");
        Console.WriteLine(Describe(mission.Judge(trip)));
    }

    private static string Describe(TripOutcome outcome) => outcome switch
    {
        TripOutcome.OnTime => "YOU ARRIVED ON TIME",
        TripOutcome.NotEvenClose => "NOT EVEN CLOSE",
        _ => "YOU DIED ON THE WAY",
    };
}
```

#### Trip.cs

```csharp
// A trip at a fraction of the speed of light. Time runs slower inside the ship.
public record Trip(double Speed, double Distance)
{
    public double YearsInsideShip => Distance / Speed;

    // Time dilation: the faster you go, the more years pass on Earth
    public double YearsOnEarth => YearsInsideShip / Math.Sqrt(1 - Speed * Speed);

    public static bool IsPossibleSpeed(double speed) => speed > 0 && speed < 1;
}
```

#### Mission.cs

```csharp
// How far into the future you want to go, and the rules for getting there.
public class Mission
{
    private const int LongestLifeOnBoard = 50;
    private const int Tolerance = 5;

    public int TargetYears { get; }

    private Mission(int targetYears)
    {
        TargetYears = targetYears;
    }

    public static Mission Random(Random random) => new(random.Next(25, 125));

    public TripOutcome Judge(Trip trip)
    {
        if (trip.YearsInsideShip > LongestLifeOnBoard) return TripOutcome.DiedOnTheWay;
        if (Math.Abs(TargetYears - trip.YearsOnEarth) <= Tolerance) return TripOutcome.OnTime;
        return TripOutcome.NotEvenClose;
    }
}
```

#### TripOutcome.cs

```csharp
public enum TripOutcome
{
    OnTime,
    NotEvenClose,
    DiedOnTheWay,
}
```

#### IPlayerInput.cs

```csharp
// Everything the game needs from the player. Each method asks until the
// answer makes sense, and returns null when there is no more input.
public interface IPlayerInput
{
    double? AskForSpeed();
    double? AskForDistance();
}
```

#### ConsoleInput.cs

```csharp
using System.Globalization;

public class ConsoleInput : IPlayerInput
{
    public double? AskForSpeed() => AskForNumber("SPEED OF SHIP (0-1)", Trip.IsPossibleSpeed);

    public double? AskForDistance() => AskForNumber("DISTANCE OF TRIP", _ => true);

    private static double? AskForNumber(string question, Func<double, bool> isAllowed)
    {
        while (true)
        {
            Console.WriteLine(question);
            string? line = Console.ReadLine();
            if (line is null) return null;

            // Always a dot for decimals, whatever language the computer speaks
            if (double.TryParse(line.Trim(), NumberStyles.Float, CultureInfo.InvariantCulture, out double number)
                && double.IsFinite(number) && isAllowed(number))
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


def read_number():
    """Returns None when there is no more input, NaN when the line isn't a number."""
    try:
        line = input()
    except EOFError:
        return None
    try:
        number = float(line.strip())
    except ValueError:
        return math.nan
    return number if math.isfinite(number) else math.nan


print("TRIP INTO THE FUTURE")

target = random.randint(25, 124)  # T
print(f"YOU WISH TO RETURN {target}")
print("YEARS IN THE FUTURE.")
print()

speed = math.nan  # V, as a fraction of the speed of light
while not 0 < speed < 1:
    print("SPEED OF SHIP (0-1)")
    speed = read_number()
    if speed is None:
        raise SystemExit  # No more input: give up quietly

distance = math.nan
while math.isnan(distance):
    print("DISTANCE OF TRIP")
    distance = read_number()
    if distance is None:
        raise SystemExit

time_inside = distance / speed                          # T1
time_outside = time_inside / math.sqrt(1 - speed ** 2)  # T2

print(f"YOU TOOK {time_inside:.2f} YEARS")
print(f"AND ARRIVED {time_outside:.2f} YEARS")
print("IN THE FUTURE.")

if time_inside > 50:
    print("YOU DIED ON THE WAY")
elif abs(target - time_outside) <= 5:
    print("YOU ARRIVED ON TIME")
else:
    print("NOT EVEN CLOSE")
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Locale;
import java.util.Random;
import java.util.Scanner;

public class TripIntoTheFuture {
    private static final Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        Random random = new Random();

        System.out.println("TRIP INTO THE FUTURE");

        int target = random.nextInt(100) + 25; // T: 25-124 years
        System.out.println("YOU WISH TO RETURN " + target);
        System.out.println("YEARS IN THE FUTURE.");
        System.out.println();

        double speed; // V, as a fraction of the speed of light
        do {
            System.out.println("SPEED OF SHIP (0-1)");
            Double answer = readNumber();
            if (answer == null) return; // No more input: give up quietly
            speed = answer;
        } while (!(speed > 0 && speed < 1));

        Double distance;
        do {
            System.out.println("DISTANCE OF TRIP");
            distance = readNumber();
            if (distance == null) return;
        } while (distance.isNaN());

        double timeInside = distance / speed;                           // T1
        double timeOutside = timeInside / Math.sqrt(1 - speed * speed);  // T2

        System.out.println(String.format(Locale.ROOT, "YOU TOOK %.2f YEARS", timeInside));
        System.out.println(String.format(Locale.ROOT, "AND ARRIVED %.2f YEARS", timeOutside));
        System.out.println("IN THE FUTURE.");

        if (timeInside > 50) {
            System.out.println("YOU DIED ON THE WAY");
        } else if (Math.abs(target - timeOutside) <= 5) {
            System.out.println("YOU ARRIVED ON TIME");
        } else {
            System.out.println("NOT EVEN CLOSE");
        }
    }

    // Returns null when there is no more input, NaN when the line isn't a number
    private static Double readNumber() {
        if (!scanner.hasNextLine()) return null;
        try {
            double number = Double.parseDouble(scanner.nextLine().trim());
            return Double.isFinite(number) ? number : Double.NaN;
        } catch (NumberFormatException e) {
            return Double.NaN;
        }
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same mission.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same mission: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        FutureTripGame game = new FutureTripGame(Mission.random(random), new ConsoleInput());
        game.run();
    }
}
```

#### FutureTripGame.java

```java
import java.util.Locale;

// The game: get your mission, choose speed and distance, see where you end up.
public class FutureTripGame {
    private final Mission mission;
    private final PlayerInput input;

    public FutureTripGame(Mission mission, PlayerInput input) {
        this.mission = mission;
        this.input = input;
    }

    public void run() {
        System.out.println("TRIP INTO THE FUTURE");
        System.out.println("YOU WISH TO RETURN " + mission.targetYears());
        System.out.println("YEARS IN THE FUTURE.");
        System.out.println();

        Double speed = input.askForSpeed();
        if (speed == null) return; // No more input: give up quietly

        Double distance = input.askForDistance();
        if (distance == null) return;

        Trip trip = new Trip(speed, distance);

        System.out.println(String.format(Locale.ROOT, "YOU TOOK %.2f YEARS", trip.yearsInsideShip()));
        System.out.println(String.format(Locale.ROOT, "AND ARRIVED %.2f YEARS", trip.yearsOnEarth()));
        System.out.println("IN THE FUTURE.");
        System.out.println(describe(mission.judge(trip)));
    }

    private static String describe(TripOutcome outcome) {
        return switch (outcome) {
            case ON_TIME -> "YOU ARRIVED ON TIME";
            case NOT_EVEN_CLOSE -> "NOT EVEN CLOSE";
            case DIED_ON_THE_WAY -> "YOU DIED ON THE WAY";
        };
    }
}
```

#### Trip.java

```java
// A trip at a fraction of the speed of light. Time runs slower inside the ship.
public record Trip(double speed, double distance) {
    public double yearsInsideShip() {
        return distance / speed;
    }

    // Time dilation: the faster you go, the more years pass on Earth
    public double yearsOnEarth() {
        return yearsInsideShip() / Math.sqrt(1 - speed * speed);
    }

    public static boolean isPossibleSpeed(double speed) {
        return speed > 0 && speed < 1;
    }
}
```

#### Mission.java

```java
import java.util.Random;

// How far into the future you want to go, and the rules for getting there.
public class Mission {
    private static final int LONGEST_LIFE_ON_BOARD = 50;
    private static final int TOLERANCE = 5;

    private final int targetYears;

    private Mission(int targetYears) {
        this.targetYears = targetYears;
    }

    public static Mission random(Random random) {
        return new Mission(random.nextInt(100) + 25);
    }

    public int targetYears() {
        return targetYears;
    }

    public TripOutcome judge(Trip trip) {
        if (trip.yearsInsideShip() > LONGEST_LIFE_ON_BOARD) return TripOutcome.DIED_ON_THE_WAY;
        if (Math.abs(targetYears - trip.yearsOnEarth()) <= TOLERANCE) return TripOutcome.ON_TIME;
        return TripOutcome.NOT_EVEN_CLOSE;
    }
}
```

#### TripOutcome.java

```java
public enum TripOutcome {
    ON_TIME,
    NOT_EVEN_CLOSE,
    DIED_ON_THE_WAY
}
```

#### PlayerInput.java

```java
// Everything the game needs from the player. Each method asks until the
// answer makes sense, and returns null when there is no more input.
public interface PlayerInput {
    Double askForSpeed();
    Double askForDistance();
}
```

#### ConsoleInput.java

```java
import java.util.Scanner;
import java.util.function.DoublePredicate;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Double askForSpeed() {
        return askForNumber("SPEED OF SHIP (0-1)", Trip::isPossibleSpeed);
    }

    @Override
    public Double askForDistance() {
        return askForNumber("DISTANCE OF TRIP", distance -> true);
    }

    private Double askForNumber(String question, DoublePredicate isAllowed) {
        while (true) {
            System.out.println(question);
            if (!scanner.hasNextLine()) return null;

            try {
                double number = Double.parseDouble(scanner.nextLine().trim());
                if (Double.isFinite(number) && isAllowed.test(number))
                    return number;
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
#include <iomanip>
#include <string>
#include <sstream>
#include <cmath>
#include <optional>
#include <random>

using namespace std;

// Returns nothing when there is no more input, NaN when the line isn't a number
optional<double> readNumber() {
    string line;
    if (!getline(cin, line)) return nullopt;

    istringstream in(line);
    in.imbue(locale::classic());
    double number;
    char extra;
    if (!(in >> number) || (in >> extra) || !isfinite(number)) return NAN;
    return number;
}

int main() {
    mt19937 rng(random_device{}());

    cout << "TRIP INTO THE FUTURE" << endl;

    int target = uniform_int_distribution<int>(25, 124)(rng); // T
    cout << "YOU WISH TO RETURN " << target << endl;
    cout << "YEARS IN THE FUTURE." << endl;
    cout << endl;

    double speed = NAN; // V, as a fraction of the speed of light
    while (!(speed > 0 && speed < 1)) {
        cout << "SPEED OF SHIP (0-1)" << endl;
        optional<double> answer = readNumber();
        if (!answer) return 0; // No more input: give up quietly
        speed = *answer;
    }

    double distance = NAN;
    while (isnan(distance)) {
        cout << "DISTANCE OF TRIP" << endl;
        optional<double> answer = readNumber();
        if (!answer) return 0;
        distance = *answer;
    }

    double timeInside = distance / speed;                         // T1
    double timeOutside = timeInside / sqrt(1 - speed * speed);    // T2

    cout << fixed << setprecision(2);
    cout << "YOU TOOK " << timeInside << " YEARS" << endl;
    cout << "AND ARRIVED " << timeOutside << " YEARS" << endl;
    cout << "IN THE FUTURE." << endl;

    if (timeInside > 50) {
        cout << "YOU DIED ON THE WAY" << endl;
    } else if (abs(target - timeOutside) <= 5) {
        cout << "YOU ARRIVED ON TIME" << endl;
    } else {
        cout << "NOT EVEN CLOSE" << endl;
    }
    return 0;
}
```

</details>

## Explanation

This game simulates a futuristic journey where the player must balance speed and distance to match a given time in the future. The player inputs the speed (as a fraction of the speed of light) and the distance, and the program calculates the time passed inside the ship (`T1 = D / V`) and on Earth (`T2 = T1 / √(1 − V²)`). You win if you arrive within 5 years of your target, but if the trip takes more than 50 years inside the ship you die of old age on the way. The trick is to go very fast: at 0.99 of the speed of light, about seven years pass on Earth for every year in the ship.

The modern versions show the years with two decimals and use a dot for decimals, whatever language your computer is set to.

## Challenges

1. **Wider Time Range**: Modify the random time generator to include a broader range of years.
2. **Higher Precision**: Increase the required precision for a successful arrival.
3. **Adjust Lifetime**: Allow players to set a custom maximum lifetime for their journey.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spacegames](./).

