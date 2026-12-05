# Starship Takeoff

**Book**: _[Computer Spacegames](https://drive.google.com/file/d/0Bxv0SsvibDMTNlMwTi1PTlVxc2M/view?resourcekey=0-kaU6eyAmIVhT3_H8RkHfHA)_  

**Author**: [Usborne Publishing](https://usborne.com/)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

In _Starship Takeoff_, you play as a starship captain who has crashed on an alien planet. The gravity is unknown, and your computer calculates the exact force needed to lift off. Your mission is to guess the correct force to escape. Guess too low, and the ship won’t lift off. Guess too high, and the fail-safe mechanism activates to prevent damage. You have ten attempts to get it right before aliens capture you.

## Pseudocode

```plaintext
START
  CLEAR screen
  DISPLAY "STARSHIP TAKE-OFF"
  SET gravity (G) to a random number between 1 and 20
  SET weight (W) to a random number between 1 and 40
  SET required force (R) = G * W
  DISPLAY "GRAVITY = G"
  FOR attempt = 1 to 10 DO
    PROMPT user for force (F)
    IF F > R THEN
      DISPLAY "TOO HIGH"
    ELSE IF F < R THEN
      DISPLAY "TOO LOW"
    ELSE
      DISPLAY "GOOD TAKE OFF"
      END
    END IF
    IF attempt < 10 THEN
      PROMPT "TRY AGAIN"
    END IF
  END FOR
  DISPLAY "YOU FAILED - THE ALIENS GOT YOU"
END
```

## Flowchart

```mermaid
flowchart TD
    A[Start] --> B[Clear Screen]
    B --> C[Display 'STARSHIP TAKE-OFF']
    C --> D[Set G = Random 1-20]
    D --> E[Set W = Random 1-40]
    E --> F[Set R = G * W]
    F --> G[Display 'GRAVITY = G']
    G --> H[For attempt = 1 to 10]
    H --> I[Prompt user for F]
    I --> J{F == R?}
    J -->|Yes| K[Display 'GOOD TAKE-OFF']
    K --> L[End]
    J -->|No| M{F > R?}
    M -->|Yes| N[Display 'TOO HIGH']
    M -->|No| O[Display 'TOO LOW']
    N --> P{attempt < 10?}
    O --> P
    P -->|Yes| Q[Prompt 'TRY AGAIN']
    Q --> I
    P -->|No| R[Display 'YOU FAILED - THE ALIENS GOT YOU']
    R --> L
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 CLS
20 PRINT "STARSHIP TAKE-OFF"
30 LET G=INT(RND*20+1)
40 LET W=INT(RND*40+1)
50 LET R=G*W
60 PRINT "GRAVITY= ";G
70 PRINT "TYPE IN FORCE"
80 FOR C=1 TO 10
90 INPUT F
100 IF F>R THEN PRINT "TOO HIGH";
110 IF F<R THEN PRINT "TOO LOW";
120 IF F=R THEN GOTO 190
130 IF C<>10 THEN PRINT ", TRY AGAIN"
140 NEXT C
150 PRINT
160 PRINT "YOU FAILED -"
170 PRINT "THE ALIENS GOT YOU"
180 STOP
190 PRINT "GOOD TAKE OFF"
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;

class StarshipTakeoff
{
    static void Main()
    {
        Console.WriteLine("STARSHIP TAKE-OFF");

        Random random = new Random();
        int gravity = random.Next(1, 21);
        int weight = random.Next(1, 41);
        int requiredForce = gravity * weight;

        Console.WriteLine($"GRAVITY= {gravity}");
        Console.WriteLine("TYPE IN FORCE");

        for (int attempt = 1; attempt <= 10; attempt++)
        {
            int? userForce = ReadNumber("? ");
            if (userForce is null) return; // No more input: give up quietly

            if (userForce > requiredForce)
            {
                Console.Write("TOO HIGH");
            }
            else if (userForce < requiredForce)
            {
                Console.Write("TOO LOW");
            }
            else
            {
                Console.WriteLine("GOOD TAKE OFF");
                return;
            }

            if (attempt != 10)
            {
                Console.WriteLine(", TRY AGAIN");
            }
        }

        Console.WriteLine();
        Console.WriteLine("YOU FAILED -");
        Console.WriteLine("THE ALIENS GOT YOU");
    }

    // Asks until it gets a whole number. Returns null when the input runs out.
    static int? ReadNumber(string prompt)
    {
        while (true)
        {
            Console.Write(prompt);
            string? line = Console.ReadLine();
            if (line is null) return null;
            if (int.TryParse(line.Trim(), out int number)) return number;
        }
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. The `Starship` knows the gravity and its own weight, and only answers *too high*, *too low* or *good take off*. `TakeoffGame` counts the ten tries, and the keyboard hides behind `IPlayerInput`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same planet.

#### Program.cs

```csharp
// Pick a seed to replay the same planet: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new TakeoffGame(Starship.OnRandomPlanet(random), new ConsoleInput());
game.Run();
```

#### TakeoffGame.cs

```csharp
// The game loop: ten tries to find the right force before the aliens arrive.
public class TakeoffGame(Starship ship, IPlayerInput input)
{
    private const int Tries = 10;

    public void Run()
    {
        Console.WriteLine("STARSHIP TAKE-OFF");
        Console.WriteLine($"GRAVITY= {ship.Gravity}");
        Console.WriteLine("TYPE IN FORCE");

        for (int attempt = 1; attempt <= Tries; attempt++)
        {
            int? force = input.AskForNumber("? ");
            if (force is null) return; // No more input: give up quietly

            LaunchResult result = ship.TryTakeOff(force.Value);

            if (result == LaunchResult.GoodTakeOff)
            {
                Console.WriteLine("GOOD TAKE OFF");
                return;
            }

            Console.Write(result == LaunchResult.TooHigh ? "TOO HIGH" : "TOO LOW");

            if (attempt != Tries)
                Console.WriteLine(", TRY AGAIN");
        }

        Console.WriteLine();
        Console.WriteLine("YOU FAILED -");
        Console.WriteLine("THE ALIENS GOT YOU");
    }
}
```

#### Starship.cs

```csharp
// The starship on a strange planet. It knows how much force a take-off needs.
public class Starship
{
    public int Gravity { get; }
    private readonly int weight;

    private Starship(int gravity, int weight)
    {
        Gravity = gravity;
        this.weight = weight;
    }

    public static Starship OnRandomPlanet(Random random) =>
        new(random.Next(1, 21), random.Next(1, 41));

    private int RequiredForce => Gravity * weight;

    public LaunchResult TryTakeOff(int force)
    {
        if (force > RequiredForce) return LaunchResult.TooHigh;
        if (force < RequiredForce) return LaunchResult.TooLow;
        return LaunchResult.GoodTakeOff;
    }
}
```

#### LaunchResult.cs

```csharp
public enum LaunchResult
{
    GoodTakeOff,
    TooHigh,
    TooLow,
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "give me a number". Where it comes from
// (keyboard, test, a panicking co-pilot) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    int? AskForNumber(string prompt);
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public int? AskForNumber(string prompt)
    {
        while (true)
        {
            Console.Write(prompt);
            string? answer = Console.ReadLine();

            if (answer is null)
                return null;

            if (int.TryParse(answer.Trim(), out int number))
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
import random


def read_number(prompt):
    """Asks until it gets a whole number. Returns None when the input runs out."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            return int(line.strip())
        except ValueError:
            pass


print("STARSHIP TAKE-OFF")

gravity = random.randint(1, 20)
weight = random.randint(1, 40)
required_force = gravity * weight

print(f"GRAVITY= {gravity}")
print("TYPE IN FORCE")

for attempt in range(1, 11):
    user_force = read_number("? ")
    if user_force is None:
        break  # No more input: give up quietly

    if user_force > required_force:
        print("TOO HIGH", end="")
    elif user_force < required_force:
        print("TOO LOW", end="")
    else:
        print("GOOD TAKE OFF")
        break

    if attempt != 10:
        print(", TRY AGAIN")
else:
    print()
    print("YOU FAILED -")
    print("THE ALIENS GOT YOU")
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class StarshipTakeoff {
    private static final Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        Random random = new Random();

        System.out.println("STARSHIP TAKE-OFF");
        int gravity = random.nextInt(20) + 1;
        int weight = random.nextInt(40) + 1;
        int requiredForce = gravity * weight;

        System.out.println("GRAVITY= " + gravity);
        System.out.println("TYPE IN FORCE");

        for (int attempt = 1; attempt <= 10; attempt++) {
            Integer userForce = readNumber("? ");
            if (userForce == null) return; // No more input: give up quietly

            if (userForce > requiredForce) {
                System.out.print("TOO HIGH");
            } else if (userForce < requiredForce) {
                System.out.print("TOO LOW");
            } else {
                System.out.println("GOOD TAKE OFF");
                return;
            }

            if (attempt != 10) {
                System.out.println(", TRY AGAIN");
            }
        }

        System.out.println();
        System.out.println("YOU FAILED -");
        System.out.println("THE ALIENS GOT YOU");
    }

    // Asks until it gets a whole number. Returns null when the input runs out.
    private static Integer readNumber(String prompt) {
        while (true) {
            System.out.print(prompt);
            System.out.flush();
            if (!scanner.hasNextLine()) return null;
            try {
                return Integer.parseInt(scanner.nextLine().trim());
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

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same planet.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same planet: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        TakeoffGame game = new TakeoffGame(Starship.onRandomPlanet(random), new ConsoleInput());
        game.run();
    }
}
```

#### TakeoffGame.java

```java
import java.util.OptionalInt;

// The game loop: ten tries to find the right force before the aliens arrive.
public class TakeoffGame {
    private static final int TRIES = 10;

    private final Starship ship;
    private final PlayerInput input;

    public TakeoffGame(Starship ship, PlayerInput input) {
        this.ship = ship;
        this.input = input;
    }

    public void run() {
        System.out.println("STARSHIP TAKE-OFF");
        System.out.println("GRAVITY= " + ship.gravity());
        System.out.println("TYPE IN FORCE");

        for (int attempt = 1; attempt <= TRIES; attempt++) {
            OptionalInt force = input.askForNumber("? ");
            if (force.isEmpty()) return; // No more input: give up quietly

            LaunchResult result = ship.tryTakeOff(force.getAsInt());

            if (result == LaunchResult.GOOD_TAKE_OFF) {
                System.out.println("GOOD TAKE OFF");
                return;
            }

            System.out.print(result == LaunchResult.TOO_HIGH ? "TOO HIGH" : "TOO LOW");

            if (attempt != TRIES)
                System.out.println(", TRY AGAIN");
        }

        System.out.println();
        System.out.println("YOU FAILED -");
        System.out.println("THE ALIENS GOT YOU");
    }
}
```

#### Starship.java

```java
import java.util.Random;

// The starship on a strange planet. It knows how much force a take-off needs.
public class Starship {
    private final int gravity;
    private final int weight;

    private Starship(int gravity, int weight) {
        this.gravity = gravity;
        this.weight = weight;
    }

    public static Starship onRandomPlanet(Random random) {
        return new Starship(random.nextInt(20) + 1, random.nextInt(40) + 1);
    }

    public int gravity() {
        return gravity;
    }

    private int requiredForce() {
        return gravity * weight;
    }

    public LaunchResult tryTakeOff(int force) {
        if (force > requiredForce()) return LaunchResult.TOO_HIGH;
        if (force < requiredForce()) return LaunchResult.TOO_LOW;
        return LaunchResult.GOOD_TAKE_OFF;
    }
}
```

#### LaunchResult.java

```java
public enum LaunchResult {
    GOOD_TAKE_OFF,
    TOO_HIGH,
    TOO_LOW
}
```

#### PlayerInput.java

```java
import java.util.OptionalInt;

// The game only needs "give me a number". Where it comes from
// (keyboard, test, a panicking co-pilot) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    OptionalInt askForNumber(String prompt);
}
```

#### ConsoleInput.java

```java
import java.util.OptionalInt;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public OptionalInt askForNumber(String prompt) {
        while (true) {
            System.out.print(prompt);
            System.out.flush();

            if (!scanner.hasNextLine())
                return OptionalInt.empty();

            try {
                return OptionalInt.of(Integer.parseInt(scanner.nextLine().trim()));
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
#include <cstdlib>
#include <ctime>

using namespace std;

// Asks until it gets a whole number. Returns nothing when the input runs out.
optional<int> readNumber(const string& prompt) {
    string line;
    while (true) {
        cout << prompt << flush;
        if (!getline(cin, line)) return nullopt;
        try {
            size_t used = 0;
            int number = stoi(line, &used);
            if (line.find_first_not_of(" \t\r", used) == string::npos) return number;
        } catch (const exception&) {
            // Not a number: ask again
        }
    }
}

int main() {
    srand(time(0));

    int gravity = rand() % 20 + 1;
    int weight = rand() % 40 + 1;
    int requiredForce = gravity * weight;

    cout << "STARSHIP TAKE-OFF" << endl;
    cout << "GRAVITY= " << gravity << endl;
    cout << "TYPE IN FORCE" << endl;

    for (int attempt = 1; attempt <= 10; attempt++) {
        optional<int> userForce = readNumber("? ");
        if (!userForce) return 0; // No more input: give up quietly

        if (*userForce > requiredForce) {
            cout << "TOO HIGH";
        } else if (*userForce < requiredForce) {
            cout << "TOO LOW";
        } else {
            cout << "GOOD TAKE OFF" << endl;
            return 0;
        }

        if (attempt != 10) {
            cout << ", TRY AGAIN" << endl;
        }
    }

    cout << endl;
    cout << "YOU FAILED -" << endl;
    cout << "THE ALIENS GOT YOU" << endl;

    return 0;
}
```

</details>

## Explanation

- The game randomly generates a gravity value and a weight value, then calculates the required force (G \* W).
- The player must guess this force within 10 attempts.
- Feedback is provided after each guess: "TOO HIGH", "TOO LOW", or "GOOD TAKE OFF".
- If the player fails all 10 attempts, they lose the game and are "captured by aliens".

## Challenges

1. **Increase Difficulty**: Limit the range of gravity and weight to make guessing harder.
2. **Add Features**: Introduce a timer to add pressure or a scoring system.
3. **Customize**: Add a storyline or visuals to enhance the immersion.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spacegames](./).
