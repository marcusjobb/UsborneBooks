# Escape!

**Book**: _[Computer Battlegames](https://drive.google.com/file/d/0Bxv0SsvibDMTVUExUjFhTURCSU0/view?usp=sharing&resourcekey=0-v2liG0G60g8b7DXjJtDBXg)_   
**Author**:  [Usborne Publishing](https://usborne.com/)    
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

The Robots have captured you, taken your weapons, and locked you up. Suddenly, you remember that you still have your sonar wristwatch, which can produce sounds of any frequency. By discovering the resonant frequency of the Robot guards, you can cause them to vibrate and collapse.

However, you must avoid frequencies that are too low or too high, as they can collapse the building or give you a terrible headache. You only have five chances to guess the correct frequency and escape the horrors of the Robot prison.

## Pseudocode

```plaintext
START
PRINT "ESCAPE!"
SET target frequency (F) to a random value between 1 and 100
INITIALIZE variables L=1 and H=1 for warnings
FOR 5 attempts:
    PROMPT "GUESS?"
    INPUT frequency guess (F1)

    IF absolute difference between F1 and F < 5 THEN
        PRINT "YOU'VE DONE IT"
        END GAME

    IF F1 > F THEN
        IF F1 - F > 40 THEN
            PRINT "TOO HIGH...OUCH"
            IF H == 2 THEN
                PRINT "YOUR HEAD ACHES - GIVE UP"
                END GAME
            END IF
            SET H = 2
        ELSE
            PRINT "NO VISIBLE EFFECT"
    END IF

    IF F1 < F THEN
        IF F - F1 > 40 THEN
            PRINT "TOO LOW...CAREFUL"
            IF L == 2 THEN
                PRINT "THE BUILDING COLLAPSED"
                END GAME
            END IF
            SET L = 2
        ELSE
            PRINT "NO VISIBLE EFFECT"
    END IF

PRINT "DISASTER - YOU FAILED"
END
```

## Flowchart

```mermaid
graph TD
    Start --> Display[Display 'ESCAPE!']
    Display --> InitTarget[Set random target frequency]
    InitTarget --> InitVariables[Initialize L and H for warnings]
    InitVariables --> Attempts[Loop for 5 attempts]
    Attempts --> GetInput[Prompt for frequency guess]
    GetInput --> CheckClose[Check if guess is within 5 of target]
    CheckClose -->|Yes| Success[Display 'YOU'VE DONE IT']
    CheckClose -->|No| CheckHigh[Check if guess is higher than target]
    CheckHigh -->|Yes| TooHigh[Check if guess is too high >40]
    TooHigh -->|Yes| WarnHeadache[Warn or End if H=2]
    TooHigh -->|No| FeedbackHigh[Display 'NO VISIBLE EFFECT']
    CheckHigh -->|No| CheckLow[Check if guess is lower than target]
    CheckLow -->|Yes| TooLow[Check if guess is too low >40]
    TooLow -->|Yes| WarnCollapse[Warn or End if L=2]
    TooLow -->|No| FeedbackLow[Display 'NO VISIBLE EFFECT']
    Attempts -->|Out of tries| Failure[Display 'DISASTER - YOU FAILED']
    Success --> End[End]
    Failure --> End
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 CLS
20 PRINT "ESCAPE"
30 LET F=INT(RND*100+1)
40 LET L=1
50 LET H=1
60 FOR G=1 TO 5
70 PRINT "GUESS? ";
80 INPUT F1
90 IF ABS(F-F1)<5 THEN GOTO 290
100 IF F-F1>40 THEN GOTO 170
110 IF F1-F>40 THEN GOTO 230
120 PRINT "NO VISIBLE EFFECT"
130 NEXT G
140 PRINT "YOU TOOK TOO LONG."
150 PRINT "THE FREQ. WAS ";F
160 STOP
170 IF L=2 THEN GOTO 210
180 PRINT "TOO LOW...CAREFUL"
190 LET L=2
200 GOTO 130
210 PRINT "THE BUILDING COLLAPSED"
220 STOP
230 IF H=2 THEN GOTO 270
240 PRINT "TOO HIGH...OUCH"
250 LET H=2
260 GOTO 130
270 PRINT "YOUR HEAD ACHES - GIVE UP"
280 STOP
290 PRINT "YOU'VE 'DONE IT"
300 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;

class Escape
{
    static void Main()
    {
        Console.WriteLine("ESCAPE!");
        Random random = new Random();
        int targetFrequency = random.Next(1, 101);
        int lowWarning = 1, highWarning = 1;

        for (int attempts = 1; attempts <= 5; attempts++)
        {
            int playerGuess;
            while (true)
            {
                Console.Write("GUESS? ");
                string? line = Console.ReadLine();
                if (line is null) return; // No more input: give up quietly
                if (int.TryParse(line, out playerGuess)) break;
            }

            if (Math.Abs(targetFrequency - playerGuess) < 5)
            {
                Console.WriteLine("YOU'VE DONE IT");
                return;
            }

            if (playerGuess < targetFrequency)
            {
                if (targetFrequency - playerGuess > 40)
                {
                    if (lowWarning == 2)
                    {
                        Console.WriteLine("THE BUILDING COLLAPSED");
                        return;
                    }
                    Console.WriteLine("TOO LOW...CAREFUL");
                    lowWarning = 2;
                }
                else
                {
                    Console.WriteLine("NO VISIBLE EFFECT");
                }
            }
            else
            {
                if (playerGuess - targetFrequency > 40)
                {
                    if (highWarning == 2)
                    {
                        Console.WriteLine("YOUR HEAD ACHES - GIVE UP");
                        return;
                    }
                    Console.WriteLine("TOO HIGH...OUCH");
                    highWarning = 2;
                }
                else
                {
                    Console.WriteLine("NO VISIBLE EFFECT");
                }
            }
        }

        Console.WriteLine("YOU TOOK TOO LONG.");
        Console.WriteLine("THE FREQ. WAS {0}", targetFrequency);
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `RobotGuards` keep their frequency secret and only tell you how they react, `EscapeGame` counts the turns and remembers if you have already shaken the building or hurt your head, and the keyboard hides behind `IPlayerInput`. It is longer than the straight conversion. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same prison.

#### Program.cs

```csharp
// Pick a seed to replay the same prison: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new EscapeGame(RobotGuards.Tuned(random), new ConsoleInput());
game.Run();
```

#### EscapeGame.cs

```csharp
// The game loop: five tries to find the frequency. Going far too low or
// far too high is forgiven once, never twice.
public class EscapeGame(RobotGuards guards, IPlayerInput input)
{
    private const int Turns = 5;

    private bool buildingHasShaken;
    private bool headHasAched;

    public void Run()
    {
        Console.WriteLine("ESCAPE!");

        for (int turn = 1; turn <= Turns; turn++)
        {
            int? guess = input.AskForNumber("GUESS?");
            if (guess is null) return; // No more input: give up quietly

            switch (guards.Listen(guess.Value))
            {
                case Resonance.FallApart:
                    Console.WriteLine("YOU'VE DONE IT");
                    return;

                case Resonance.FarTooLow when buildingHasShaken:
                    Console.WriteLine("THE BUILDING COLLAPSED");
                    return;

                case Resonance.FarTooLow:
                    Console.WriteLine("TOO LOW...CAREFUL");
                    buildingHasShaken = true;
                    break;

                case Resonance.FarTooHigh when headHasAched:
                    Console.WriteLine("YOUR HEAD ACHES - GIVE UP");
                    return;

                case Resonance.FarTooHigh:
                    Console.WriteLine("TOO HIGH...OUCH");
                    headHasAched = true;
                    break;

                default:
                    Console.WriteLine("NO VISIBLE EFFECT");
                    break;
            }
        }

        Console.WriteLine("YOU TOOK TOO LONG.");
        Console.WriteLine($"THE FREQ. WAS {guards.RevealFrequency()}");
    }
}
```

#### RobotGuards.cs

```csharp
// The robot guards. They vibrate at one secret frequency and fall apart
// if your wristwatch hits it closely enough.
public class RobotGuards
{
    private const int CloseEnough = 5; // How near you must get to make them fall apart
    private const int DangerZone = 40; // Further away than this and something bad happens

    private readonly int resonantFrequency;

    private RobotGuards(int resonantFrequency)
    {
        this.resonantFrequency = resonantFrequency;
    }

    public static RobotGuards Tuned(Random random) => new(random.Next(1, 101));

    public int RevealFrequency() => resonantFrequency;

    public Resonance Listen(int frequency)
    {
        int distance = resonantFrequency - frequency;

        if (Math.Abs(distance) < CloseEnough) return Resonance.FallApart;
        if (distance > DangerZone) return Resonance.FarTooLow;
        if (-distance > DangerZone) return Resonance.FarTooHigh;
        return Resonance.NoVisibleEffect;
    }
}
```

#### Resonance.cs

```csharp
public enum Resonance
{
    FallApart,       // You found it: the guards shake themselves to pieces
    NoVisibleEffect,
    FarTooLow,       // The building starts to shake
    FarTooHigh,      // Your head starts to ache
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "give me a number". Where it comes from
// (keyboard, test, a very bored robot guard) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    int? AskForNumber(string question);
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public int? AskForNumber(string question)
    {
        while (true)
        {
            Console.Write($"{question} ");
            string? answer = Console.ReadLine();

            if (answer is null)
                return null;

            if (int.TryParse(answer, out int number))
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

print("ESCAPE!")

frequency = random.randint(1, 100)
low_warning = 1
high_warning = 1

for attempt in range(5):
    while True:
        try:
            guess = int(input("GUESS? "))
            break
        except ValueError:
            pass  # Not a number: ask again
        except EOFError:
            raise SystemExit  # No more input: give up quietly

    if abs(frequency - guess) < 5:
        print("YOU'VE DONE IT")
        break

    if guess < frequency:
        if frequency - guess > 40:
            if low_warning == 2:
                print("THE BUILDING COLLAPSED")
                break
            print("TOO LOW...CAREFUL")
            low_warning = 2
        else:
            print("NO VISIBLE EFFECT")
    else:
        if guess - frequency > 40:
            if high_warning == 2:
                print("YOUR HEAD ACHES - GIVE UP")
                break
            print("TOO HIGH...OUCH")
            high_warning = 2
        else:
            print("NO VISIBLE EFFECT")
else:
    print("YOU TOOK TOO LONG.")
    print(f"THE FREQ. WAS {frequency}")
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Scanner;
import java.util.Random;

public class Escape {
    public static void main(String[] args) {
        System.out.println("ESCAPE!");

        Random random = new Random();
        Scanner scanner = new Scanner(System.in);

        int frequency = random.nextInt(100) + 1;
        int lowWarning = 1, highWarning = 1;

        for (int attempt = 1; attempt <= 5; attempt++) {
            int guess;
            while (true) {
                System.out.print("GUESS? ");
                if (!scanner.hasNextLine()) return; // No more input: give up quietly
                try {
                    guess = Integer.parseInt(scanner.nextLine().trim());
                    break;
                } catch (NumberFormatException e) {
                    // Not a number: ask again
                }
            }

            if (Math.abs(frequency - guess) < 5) {
                System.out.println("YOU'VE DONE IT");
                return;
            }

            if (guess < frequency) {
                if (frequency - guess > 40) {
                    if (lowWarning == 2) {
                        System.out.println("THE BUILDING COLLAPSED");
                        return;
                    }
                    System.out.println("TOO LOW...CAREFUL");
                    lowWarning = 2;
                } else {
                    System.out.println("NO VISIBLE EFFECT");
                }
            } else {
                if (guess - frequency > 40) {
                    if (highWarning == 2) {
                        System.out.println("YOUR HEAD ACHES - GIVE UP");
                        return;
                    }
                    System.out.println("TOO HIGH...OUCH");
                    highWarning = 2;
                } else {
                    System.out.println("NO VISIBLE EFFECT");
                }
            }
        }

        System.out.println("YOU TOOK TOO LONG.");
        System.out.printf("THE FREQ. WAS %d\n", frequency);
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same prison.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same prison: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        EscapeGame game = new EscapeGame(RobotGuards.tuned(random), new ConsoleInput());
        game.run();
    }
}
```

#### EscapeGame.java

```java
import java.util.OptionalInt;

// The game loop: five tries to find the frequency. Going far too low or
// far too high is forgiven once, never twice.
public class EscapeGame {
    private static final int TURNS = 5;

    private final RobotGuards guards;
    private final PlayerInput input;

    private boolean buildingHasShaken = false;
    private boolean headHasAched = false;

    public EscapeGame(RobotGuards guards, PlayerInput input) {
        this.guards = guards;
        this.input = input;
    }

    public void run() {
        System.out.println("ESCAPE!");

        for (int turn = 1; turn <= TURNS; turn++) {
            OptionalInt guess = input.askForNumber("GUESS?");
            if (guess.isEmpty()) return; // No more input: give up quietly

            switch (guards.listen(guess.getAsInt())) {
                case FALL_APART -> {
                    System.out.println("YOU'VE DONE IT");
                    return;
                }
                case FAR_TOO_LOW -> {
                    if (buildingHasShaken) {
                        System.out.println("THE BUILDING COLLAPSED");
                        return;
                    }
                    System.out.println("TOO LOW...CAREFUL");
                    buildingHasShaken = true;
                }
                case FAR_TOO_HIGH -> {
                    if (headHasAched) {
                        System.out.println("YOUR HEAD ACHES - GIVE UP");
                        return;
                    }
                    System.out.println("TOO HIGH...OUCH");
                    headHasAched = true;
                }
                case NO_VISIBLE_EFFECT -> System.out.println("NO VISIBLE EFFECT");
            }
        }

        System.out.println("YOU TOOK TOO LONG.");
        System.out.println("THE FREQ. WAS " + guards.revealFrequency());
    }
}
```

#### RobotGuards.java

```java
import java.util.Random;

// The robot guards. They vibrate at one secret frequency and fall apart
// if your wristwatch hits it closely enough.
public class RobotGuards {
    private static final int CLOSE_ENOUGH = 5; // How near you must get to make them fall apart
    private static final int DANGER_ZONE = 40; // Further away than this and something bad happens

    private final int resonantFrequency;

    private RobotGuards(int resonantFrequency) {
        this.resonantFrequency = resonantFrequency;
    }

    public static RobotGuards tuned(Random random) {
        return new RobotGuards(random.nextInt(100) + 1);
    }

    public int revealFrequency() {
        return resonantFrequency;
    }

    public Resonance listen(int frequency) {
        int distance = resonantFrequency - frequency;

        if (Math.abs(distance) < CLOSE_ENOUGH) return Resonance.FALL_APART;
        if (distance > DANGER_ZONE) return Resonance.FAR_TOO_LOW;
        if (-distance > DANGER_ZONE) return Resonance.FAR_TOO_HIGH;
        return Resonance.NO_VISIBLE_EFFECT;
    }
}
```

#### Resonance.java

```java
public enum Resonance {
    FALL_APART,        // You found it: the guards shake themselves to pieces
    NO_VISIBLE_EFFECT,
    FAR_TOO_LOW,       // The building starts to shake
    FAR_TOO_HIGH       // Your head starts to ache
}
```

#### PlayerInput.java

```java
import java.util.OptionalInt;

// The game only needs "give me a number". Where it comes from
// (keyboard, test, a very bored robot guard) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    OptionalInt askForNumber(String question);
}
```

#### ConsoleInput.java

```java
import java.util.OptionalInt;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public OptionalInt askForNumber(String question) {
        while (true) {
            System.out.print(question + " ");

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
#include <limits>
#include <cmath>
#include <cstdlib>
#include <ctime>

using namespace std;

int main() {
    cout << "ESCAPE!" << endl;
    srand(time(0));

    int frequency = rand() % 100 + 1;
    int lowWarning = 1, highWarning = 1;

    for (int attempt = 0; attempt < 5; attempt++) {
        int guess;
        while (true) {
            cout << "GUESS? ";
            if (cin >> guess) break;
            if (cin.eof()) return 0; // No more input: give up quietly
            cin.clear(); // Not a number: throw away the line and ask again
            cin.ignore(numeric_limits<streamsize>::max(), '\n');
        }

        if (abs(frequency - guess) < 5) {
            cout << "YOU'VE DONE IT" << endl;
            return 0;
        }

        if (guess < frequency) {
            if (frequency - guess > 40) {
                if (lowWarning == 2) {
                    cout << "THE BUILDING COLLAPSED" << endl;
                    return 0;
                }
                cout << "TOO LOW...CAREFUL" << endl;
                lowWarning = 2;
            } else {
                cout << "NO VISIBLE EFFECT" << endl;
            }
        } else {
            if (guess - frequency > 40) {
                if (highWarning == 2) {
                    cout << "YOUR HEAD ACHES - GIVE UP" << endl;
                    return 0;
                }
                cout << "TOO HIGH...OUCH" << endl;
                highWarning = 2;
            } else {
                cout << "NO VISIBLE EFFECT" << endl;
            }
        }
    }

    cout << "YOU TOOK TOO LONG." << endl;
    cout << "THE FREQ. WAS " << frequency << endl;
    return 0;
}
```

</details>

## Explanation

In "Escape!" the player must guess the resonant frequency of the Robot guards to escape. The game gives feedback based on the player's guess, warning them if the guess is too low or too high and within dangerous thresholds. The player has five attempts to guess the correct frequency.

## Challenges

1. **Increase Difficulty**: Reduce the number of attempts to three or lower.
2. **Add Features**: Introduce multiple robots with different frequencies to guess.
3. **Customize**: Allow players to adjust the frequency range or number of attempts.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Battlegames](./).
