# Robot Missile

**Book**: _[Computer Battlegames](https://drive.google.com/file/d/0Bxv0SsvibDMTVUExUjFhTURCSU0/view?usp=sharing&resourcekey=0-v2liG0G60g8b7DXjJtDBXg)_   
**Author**:  [Usborne Publishing](https://usborne.com/)    
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

The year is 2582 and Earth is under threat! A lethal robot missile has landed, and only you can find the secret code to defuse it. You have four chances to guess the correct letter before the missile blows up. Will you save the planet?

## Pseudocode

```plaintext
START
PRINT game title and instructions
GENERATE a random secret letter
FOR 4 GUESSES:
    PROMPT player for a letter
    IF guess matches the secret letter THEN
        PRINT success message
        END
    ELSE
        PROVIDE a hint if the guess is earlier or later in the alphabet
PRINT failure message with the correct letter
END
```

## Flowchart

```mermaid
graph TD
    Start --> Init[Initialize variables]
    Init --> Loop[Start loop 4 guesses]
    Loop --> Input[Prompt player for a guess]
    Input --> Check[Check guess against secret letter]
    Check -->|Correct| Success[Print success message]
    Success --> End[Game ends]
    Check -->|Incorrect| Hint[Provide hint]
    Hint --> Loop
    Loop -->|Out of guesses| Failure[Print failure message]
    Failure --> End
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 PRINT "ROBOT MISSILE"
20 PRINT
30 PRINT "TYPE THE CORRECT CODE"
40 PRINT "LETTER (A-Z) TO"
50 PRINT "DEFUSE THE MISSILE."
60 PRINT "YOU HAVE 4 CHANCES"
70 PRINT
80 LET C$=CHR$(37+INT(RND*26+1))
90 FOR G=1 TO 4
100 INPUT G$
110 IF G$=C$ THEN GOTO 210
120 IF G$<C$ THEN PRINT "LATER";
130 IF G$>C$ THEN PRINT "EARLIER";
140 PRINT " THAN ";G$
150 NEXT G
160 PRINT
170 PRINT "BOOOOOOOOMMM..."
180 PRINT "YOU BLEW IT."
190 PRINT "THE CORRECT CODE WAS";C$
200 STOP
210 PRINT "TICK...FZZZZ...CLICK..."
220 PRINT "YOU DID IT"
230 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;

class RobotMissile
{
    static void Main()
    {
        Console.WriteLine("Robot Missile\n");
        Console.WriteLine("Type the correct code letter (A-Z) to defuse the missile.");
        Console.WriteLine("You have 4 chances.\n");

        Random random = new Random();
        char secretCode = (char)(random.Next(26) + 'A');

        for (int attempts = 0; attempts < 4; attempts++)
        {
            Console.Write("Enter your guess: ");
            string? line = Console.ReadLine();
            if (line is null) return; // No more input: give up quietly

            string input = line.ToUpper();

            if (input.Length != 1 || input[0] < 'A' || input[0] > 'Z')
            {
                Console.WriteLine("Invalid input. Please enter a letter A-Z.");
                attempts--;
                continue;
            }

            char guess = input[0];

            if (guess == secretCode)
            {
                Console.WriteLine("Tick... Fzzzz... Click... You did it!");
                return;
            }

            if (guess < secretCode)
                Console.WriteLine("Later than " + guess);
            else
                Console.WriteLine("Earlier than " + guess);
        }

        Console.WriteLine("Boom... You blew it! The correct code was " + secretCode);
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. The `Missile` keeps its secret and only answers *later*, *earlier* or *defused*. `MissileGame` counts the chances, and the keyboard hides behind `IPlayerInput`. Twenty-three lines of BASIC became six files. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same missile.

#### Program.cs

```csharp
// Pick a seed to replay the same missile: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new MissileGame(Missile.Armed(random), new ConsoleInput());
game.Run();
```

#### MissileGame.cs

```csharp
// The game loop: four chances to type the right code letter.
public class MissileGame(Missile missile, IPlayerInput input)
{
    private const int Chances = 4;

    public void Run()
    {
        ShowIntro();

        for (int chance = 1; chance <= Chances; chance++)
        {
            char? guess = input.AskForLetter("Enter your guess:");
            if (guess is null) return; // No more input: give up quietly

            GuessResult result = missile.TryDefuse(guess.Value);

            if (result == GuessResult.Defused)
            {
                Console.WriteLine("Tick... Fzzzz... Click... You did it!");
                return;
            }

            Console.WriteLine(Hint(result, guess.Value));
        }

        Console.WriteLine($"Boom... You blew it! The correct code was {missile.RevealCode()}");
    }

    private static void ShowIntro()
    {
        Console.WriteLine("Robot Missile\n");
        Console.WriteLine("Type the correct code letter (A-Z) to defuse the missile.");
        Console.WriteLine($"You have {Chances} chances.\n");
    }

    private static string Hint(GuessResult result, char guess) => result switch
    {
        GuessResult.Later => $"Later than {guess}",
        GuessResult.Earlier => $"Earlier than {guess}",
        _ => "",
    };
}
```

#### Missile.cs

```csharp
// The robot missile. It knows its secret code letter and nothing else.
public class Missile
{
    private readonly char secretCode;

    private Missile(char secretCode)
    {
        this.secretCode = secretCode;
    }

    public static Missile Armed(Random random) => new((char)('A' + random.Next(26)));

    public char RevealCode() => secretCode;

    public GuessResult TryDefuse(char guess)
    {
        if (guess == secretCode) return GuessResult.Defused;
        return guess < secretCode ? GuessResult.Later : GuessResult.Earlier;
    }
}
```

#### GuessResult.cs

```csharp
public enum GuessResult
{
    Defused,
    Later,   // The secret letter comes later in the alphabet
    Earlier, // The secret letter comes earlier in the alphabet
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "give me a letter". Where it comes from
// (keyboard, test, a very nervous robot) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    char? AskForLetter(string question);
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public char? AskForLetter(string question)
    {
        while (true)
        {
            Console.Write($"{question} ");
            string? answer = Console.ReadLine();

            if (answer is null)
                return null;

            answer = answer.Trim().ToUpper();

            if (answer.Length == 1 && answer[0] is >= 'A' and <= 'Z')
                return answer[0];

            Console.WriteLine("Invalid input. Please enter a letter A-Z.");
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

print("Robot Missile\n")
print("Type the correct code letter (A-Z) to defuse the missile.")
print("You have 4 chances.\n")

secret_code = chr(random.randint(65, 90))

chances = 4

while chances > 0:
    try:
        guess = input("Enter your guess: ").upper()
    except EOFError:
        break  # No more input: give up quietly

    if len(guess) != 1 or not ('A' <= guess <= 'Z'):
        print("Invalid input. Please enter a single letter A-Z.")
        continue  # A typo doesn't cost a chance

    if guess == secret_code:
        print("Tick... Fzzzz... Click... You did it!")
        break

    chances -= 1

    if guess < secret_code:
        print(f"Later than {guess}")
    else:
        print(f"Earlier than {guess}")

if chances == 0:
    print(f"Boom... You blew it! The correct code was {secret_code}")
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class RobotMissile {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        Random random = new Random();

        System.out.println("Robot Missile\n");
        System.out.println("Type the correct code letter (A-Z) to defuse the missile.");
        System.out.println("You have 4 chances.\n");

        char secretCode = (char) (random.nextInt(26) + 'A');

        for (int attempts = 0; attempts < 4; attempts++) {
            System.out.print("Enter your guess: ");
            if (!scanner.hasNextLine()) return; // No more input: give up quietly

            String input = scanner.nextLine().toUpperCase();

            if (input.length() != 1 || input.charAt(0) < 'A' || input.charAt(0) > 'Z') {
                System.out.println("Invalid input. Please enter a single letter A-Z.");
                attempts--;
                continue;
            }

            char guess = input.charAt(0);

            if (guess == secretCode) {
                System.out.println("Tick... Fzzzz... Click... You did it!");
                return;
            }

            if (guess < secretCode) {
                System.out.println("Later than " + guess);
            } else {
                System.out.println("Earlier than " + guess);
            }
        }

        System.out.println("Boom... You blew it! The correct code was " + secretCode);
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same missile.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same missile: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        MissileGame game = new MissileGame(Missile.armed(random), new ConsoleInput());
        game.run();
    }
}
```

#### MissileGame.java

```java
import java.util.Optional;

// The game loop: four chances to type the right code letter.
public class MissileGame {
    private static final int CHANCES = 4;

    private final Missile missile;
    private final PlayerInput input;

    public MissileGame(Missile missile, PlayerInput input) {
        this.missile = missile;
        this.input = input;
    }

    public void run() {
        showIntro();

        for (int chance = 1; chance <= CHANCES; chance++) {
            Optional<Character> answer = input.askForLetter("Enter your guess:");
            if (answer.isEmpty()) return; // No more input: give up quietly

            char guess = answer.get();
            GuessResult result = missile.tryDefuse(guess);

            if (result == GuessResult.DEFUSED) {
                System.out.println("Tick... Fzzzz... Click... You did it!");
                return;
            }

            System.out.println(hint(result, guess));
        }

        System.out.println("Boom... You blew it! The correct code was " + missile.revealCode());
    }

    private static void showIntro() {
        System.out.println("Robot Missile\n");
        System.out.println("Type the correct code letter (A-Z) to defuse the missile.");
        System.out.println("You have " + CHANCES + " chances.\n");
    }

    private static String hint(GuessResult result, char guess) {
        return switch (result) {
            case LATER -> "Later than " + guess;
            case EARLIER -> "Earlier than " + guess;
            case DEFUSED -> "";
        };
    }
}
```

#### Missile.java

```java
import java.util.Random;

// The robot missile. It knows its secret code letter and nothing else.
public class Missile {
    private final char secretCode;

    private Missile(char secretCode) {
        this.secretCode = secretCode;
    }

    public static Missile armed(Random random) {
        return new Missile((char) ('A' + random.nextInt(26)));
    }

    public char revealCode() {
        return secretCode;
    }

    public GuessResult tryDefuse(char guess) {
        if (guess == secretCode) return GuessResult.DEFUSED;
        return guess < secretCode ? GuessResult.LATER : GuessResult.EARLIER;
    }
}
```

#### GuessResult.java

```java
public enum GuessResult {
    DEFUSED,
    LATER,   // The secret letter comes later in the alphabet
    EARLIER  // The secret letter comes earlier in the alphabet
}
```

#### PlayerInput.java

```java
import java.util.Optional;

// The game only needs "give me a letter". Where it comes from
// (keyboard, test, a very nervous robot) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<Character> askForLetter(String question);
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Optional<Character> askForLetter(String question) {
        while (true) {
            System.out.print(question + " ");

            if (!scanner.hasNextLine())
                return Optional.empty();

            String answer = scanner.nextLine().trim().toUpperCase();

            if (answer.length() == 1 && answer.charAt(0) >= 'A' && answer.charAt(0) <= 'Z')
                return Optional.of(answer.charAt(0));

            System.out.println("Invalid input. Please enter a letter A-Z.");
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
#include <cctype>
#include <cstdlib>
#include <ctime>

using namespace std;

int main() {
    cout << "Robot Missile\n" << endl;
    cout << "Type the correct code letter (A-Z) to defuse the missile." << endl;
    cout << "You have 4 chances.\n" << endl;

    srand(time(0));
    char secretCode = 'A' + rand() % 26;

    for (int attempts = 0; attempts < 4; ++attempts) {
        cout << "Enter your guess: ";
        string input;
        if (!(cin >> input)) return 0; // No more input: give up quietly

        for (char& c : input) c = toupper(static_cast<unsigned char>(c));

        if (input.length() != 1 || input[0] < 'A' || input[0] > 'Z') {
            cout << "Invalid input. Please enter a letter A-Z." << endl;
            --attempts;
            continue;
        }

        char guess = input[0];

        if (guess == secretCode) {
            cout << "Tick... Fzzzz... Click... You did it!" << endl;
            return 0;
        }

        if (guess < secretCode) {
            cout << "Later than " << guess << endl;
        } else {
            cout << "Earlier than " << guess << endl;
        }
    }

    cout << "Boom... You blew it! The correct code was " << secretCode << endl;
    return 0;
}
```

</details>

## Explanation

In "Robot Missile," you must guess the secret letter to defuse the missile. You are given hints whether your guess is earlier or later in the alphabet. The game ends either in success if you guess correctly or failure if you run out of attempts.

## Challenges

1. **Adjust difficulty**: Change the number of attempts allowed.
2. **Expand alphabet**: Use numbers or symbols as part of the code.
3. **Add timer**: Limit the total time available to guess.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Battlegames](./).
