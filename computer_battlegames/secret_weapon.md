# Secret Weapon

**Book**: _[Computer Battlegames](https://drive.google.com/file/d/0Bxv0SsvibDMTVUExUjFhTURCSU0/view?usp=sharing&resourcekey=0-v2liG0G60g8b7DXjJtDBXg)_   
**Author**:  [Usborne Publishing](https://usborne.com/)    
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

If you could destroy the main Robot Spare Parts Store, which lies underground somewhere in the eastern wastes of the U.R.S., you could cripple the robot attack quite severely.

You have a new secret weapon, as yet unknown to the robots, which can cut silently through solid rock, vaporizing everything in its path. The Store is very cleverly concealed though. All you can do is aim your weapon blindly and hope you get somewhere near the target.

Your computer will ask for a difficulty number (the smallest number allowed is 4) and then ask for your guesses for the X and Y coordinates of the target. (Enter these separately, pressing RETURN, NEWLINE or ENTER after each one.)

For a clue to the possible values of X and Y, look carefully at the program listing.

## Pseudocode

```plaintext
START
Clear screen
Display game title and instructions
Prompt player for difficulty level (D)
Validate difficulty (D >= 4)
Generate random coordinates X and Y within difficulty range
FOR each guess (G) up to D+5:
    Prompt player to input X1 and Y1
    Calculate distance Z = sqrt((X - X1)^2 + (Y - Y1)^2)
    IF Z == 0 THEN
        Display success message
        End game
    ELSE IF Z <= 3 THEN
        Display "Close"
    ELSE
        Display "Not even close"
    ENDIF
ENDFOR
Display failure message
END
```

## Flowchart

```mermaid
flowchart TD
    Start --> ClearScreen["Clear screen"]
    ClearScreen --> Title["Display game title and instructions"]
    Title --> Difficulty["Prompt player for difficulty level"]
    Difficulty --> Validate["Validate difficulty (D >= 4)"]
    Validate --> Generate["Generate random coordinates X and Y"]
    Generate --> GuessLoop["FOR each guess (G) up to D+5"]
    GuessLoop --> InputGuess["Prompt player for X1 and Y1"]
    InputGuess --> Calculate["Calculate distance Z"]
    Calculate -->|Z == 0| Success["Display success message"]
    Success --> End["End game"]
    Calculate -->|Z <= 3| Close["Display 'Close'"]
    Close --> GuessLoop
    Calculate -->|Z > 3| Far["Display 'Not even close'"]
    Far --> GuessLoop
    GuessLoop --> Failure["Display failure message"]
    Failure --> End
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 CLS
20 PRINT "SECRET WEAPON"
30 PRINT "ENTER DIFFICULTY "
40 INPUT D
50 IF D<4 THEN GOTO 30
60 LET X=INT(RND*D+1)
70 LET Y=INT(RND*D+1)
80 FOR G=1 TO D+5
90 PRINT "GUESSES FOR X AND Y"
100 INPUT X1
110 INPUT Y1
120 LET Z=SQR((X-X1)*(X-X1)+(Y-Y1)*(Y-Y1))
130 IF Z=0 THEN GOTO 200
140 IF Z<=3 THEN PRINT "CLOSE"
150 IF Z>3 THEN PRINT "NOT EVEN CLOSE"
160 NEXT G
170 PRINT "THE ROBOTS HAVE SEEN"
180 PRINT "YOU - AGGHHHHH....."
190 STOP
200 PRINT "YOU DESTROYED IT IN "
210 PRINT G; " GOES"
220 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;

class Program
{
    static void Main()
    {
        Console.Clear();
        Console.WriteLine("SECRET WEAPON");

        int? difficulty = ReadNumber("ENTER DIFFICULTY (minimum 4):");
        while (difficulty is not null && difficulty < 4)
        {
            difficulty = ReadNumber("ENTER DIFFICULTY (minimum 4):");
        }
        if (difficulty is null) return; // No more input: give up quietly

        Random rand = new Random();
        int targetX = rand.Next(1, difficulty.Value + 1);
        int targetY = rand.Next(1, difficulty.Value + 1);

        for (int g = 1; g <= difficulty + 5; g++)
        {
            int? guessX = ReadNumber("GUESS X:");
            int? guessY = guessX is null ? null : ReadNumber("GUESS Y:");
            if (guessX is null || guessY is null) return;

            double distance = Math.Sqrt(Math.Pow(targetX - guessX.Value, 2) + Math.Pow(targetY - guessY.Value, 2));

            if (distance == 0)
            {
                Console.WriteLine($"YOU DESTROYED IT IN {g} GOES!");
                return;
            }
            else if (distance <= 3)
            {
                Console.WriteLine("CLOSE");
            }
            else
            {
                Console.WriteLine("NOT EVEN CLOSE");
            }
        }

        Console.WriteLine("THE ROBOTS HAVE SEEN YOU - AGGHHHHH.....");
    }

    // Asks until it gets a whole number. Returns null when there is no more input.
    static int? ReadNumber(string prompt)
    {
        while (true)
        {
            Console.WriteLine(prompt);
            string? line = Console.ReadLine();
            if (line is null) return null;
            if (int.TryParse(line, out int number)) return number;
            Console.WriteLine("Please enter a whole number.");
        }
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. The `HiddenWeapon` keeps its position secret and only tells you *destroyed*, *close* or *not even close*. `WeaponHunt` counts your goes, and the keyboard hides behind `IPlayerInput`.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same hiding place.

#### Program.cs

```csharp
// Pick a seed to replay the same hiding place: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new WeaponHunt(random, new ConsoleInput());
game.Run();
```

#### WeaponHunt.cs

```csharp
// The game loop: pick a difficulty, then hunt for the weapon before the robots see you.
public class WeaponHunt(Random random, IPlayerInput input)
{
    private const int MinimumDifficulty = 4;
    private const int ExtraGoes = 5;

    public void Run()
    {
        Console.Clear();
        Console.WriteLine("SECRET WEAPON");

        int? difficulty = AskForDifficulty();
        if (difficulty is null) return; // No more input: give up quietly

        HiddenWeapon weapon = HiddenWeapon.HideIn(difficulty.Value, random);

        for (int go = 1; go <= difficulty + ExtraGoes; go++)
        {
            int? guessX = input.AskForNumber("GUESS X:");
            int? guessY = guessX is null ? null : input.AskForNumber("GUESS Y:");
            if (guessX is null || guessY is null) return;

            ShotResult result = weapon.FireAt(guessX.Value, guessY.Value);

            if (result == ShotResult.Destroyed)
            {
                Console.WriteLine($"YOU DESTROYED IT IN {go} GOES!");
                return;
            }

            Console.WriteLine(result == ShotResult.Close ? "CLOSE" : "NOT EVEN CLOSE");
        }

        Console.WriteLine("THE ROBOTS HAVE SEEN YOU - AGGHHHHH.....");
    }

    private int? AskForDifficulty()
    {
        int? difficulty;
        do
        {
            difficulty = input.AskForNumber($"ENTER DIFFICULTY (minimum {MinimumDifficulty}):");
        } while (difficulty is not null && difficulty < MinimumDifficulty);

        return difficulty;
    }
}
```

#### HiddenWeapon.cs

```csharp
// The robots' secret weapon, hidden somewhere on a grid of size x size.
public class HiddenWeapon
{
    private readonly int x;
    private readonly int y;

    private HiddenWeapon(int x, int y)
    {
        this.x = x;
        this.y = y;
    }

    public static HiddenWeapon HideIn(int size, Random random) =>
        new(random.Next(1, size + 1), random.Next(1, size + 1));

    public ShotResult FireAt(int guessX, int guessY)
    {
        double distance = Math.Sqrt(Math.Pow(x - guessX, 2) + Math.Pow(y - guessY, 2));

        if (distance == 0) return ShotResult.Destroyed;
        return distance <= 3 ? ShotResult.Close : ShotResult.NotEvenClose;
    }
}
```

#### ShotResult.cs

```csharp
public enum ShotResult
{
    Destroyed,
    Close,        // Within 3 squares
    NotEvenClose,
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "ask for a whole number". Where it comes from
// (keyboard, test, a robot spy) is somebody else's problem.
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
            Console.WriteLine(question);
            string? line = Console.ReadLine();

            if (line is null) return null;
            if (int.TryParse(line, out int number)) return number;

            Console.WriteLine("Please enter a whole number.");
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
    """Asks until it gets a whole number. Returns None when there is no more input."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")
        except EOFError:
            return None


def main():
    print("SECRET WEAPON")

    difficulty = read_number("ENTER DIFFICULTY (minimum 4): ")
    while difficulty is not None and difficulty < 4:
        difficulty = read_number("ENTER DIFFICULTY (minimum 4): ")
    if difficulty is None:
        return  # No more input: give up quietly

    target_x = random.randint(1, difficulty)
    target_y = random.randint(1, difficulty)

    for g in range(1, difficulty + 6):
        guess_x = read_number("GUESS X: ")
        guess_y = None if guess_x is None else read_number("GUESS Y: ")
        if guess_x is None or guess_y is None:
            return

        distance = math.sqrt((target_x - guess_x) ** 2 + (target_y - guess_y) ** 2)

        if distance == 0:
            print(f"YOU DESTROYED IT IN {g} GOES!")
            return
        elif distance <= 3:
            print("CLOSE")
        else:
            print("NOT EVEN CLOSE")

    print("THE ROBOTS HAVE SEEN YOU - AGGHHHHH.....")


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

public class SecretWeapon {
    static final Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        Random random = new Random();

        System.out.println("SECRET WEAPON");

        Integer difficulty = readNumber("ENTER DIFFICULTY (minimum 4): ");
        while (difficulty != null && difficulty < 4) {
            difficulty = readNumber("ENTER DIFFICULTY (minimum 4): ");
        }
        if (difficulty == null) return; // No more input: give up quietly

        int targetX = random.nextInt(difficulty) + 1;
        int targetY = random.nextInt(difficulty) + 1;

        for (int g = 1; g <= difficulty + 5; g++) {
            Integer guessX = readNumber("GUESS X: ");
            Integer guessY = guessX == null ? null : readNumber("GUESS Y: ");
            if (guessX == null || guessY == null) return;

            double distance = Math.sqrt(Math.pow(targetX - guessX, 2) + Math.pow(targetY - guessY, 2));

            if (distance == 0) {
                System.out.println("YOU DESTROYED IT IN " + g + " GOES!");
                return;
            } else if (distance <= 3) {
                System.out.println("CLOSE");
            } else {
                System.out.println("NOT EVEN CLOSE");
            }
        }

        System.out.println("THE ROBOTS HAVE SEEN YOU - AGGHHHHH.....");
    }

    // Asks until it gets a whole number. Returns null when there is no more input.
    static Integer readNumber(String prompt) {
        while (true) {
            System.out.print(prompt);
            if (!scanner.hasNextLine()) return null;
            try {
                return Integer.parseInt(scanner.nextLine().trim());
            } catch (NumberFormatException e) {
                System.out.println("Please enter a whole number.");
            }
        }
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same hiding place.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same hiding place: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        WeaponHunt game = new WeaponHunt(random, new ConsoleInput());
        game.run();
    }
}
```

#### WeaponHunt.java

```java
import java.util.OptionalInt;
import java.util.Random;

// The game loop: pick a difficulty, then hunt for the weapon before the robots see you.
public class WeaponHunt {
    private static final int MINIMUM_DIFFICULTY = 4;
    private static final int EXTRA_GOES = 5;

    private final Random random;
    private final PlayerInput input;

    public WeaponHunt(Random random, PlayerInput input) {
        this.random = random;
        this.input = input;
    }

    public void run() {
        System.out.println("SECRET WEAPON");

        OptionalInt difficulty = askForDifficulty();
        if (difficulty.isEmpty()) return; // No more input: give up quietly

        HiddenWeapon weapon = HiddenWeapon.hideIn(difficulty.getAsInt(), random);

        for (int go = 1; go <= difficulty.getAsInt() + EXTRA_GOES; go++) {
            OptionalInt guessX = input.askForNumber("GUESS X:");
            if (guessX.isEmpty()) return;
            OptionalInt guessY = input.askForNumber("GUESS Y:");
            if (guessY.isEmpty()) return;

            ShotResult result = weapon.fireAt(guessX.getAsInt(), guessY.getAsInt());

            if (result == ShotResult.DESTROYED) {
                System.out.println("YOU DESTROYED IT IN " + go + " GOES!");
                return;
            }

            System.out.println(result == ShotResult.CLOSE ? "CLOSE" : "NOT EVEN CLOSE");
        }

        System.out.println("THE ROBOTS HAVE SEEN YOU - AGGHHHHH.....");
    }

    private OptionalInt askForDifficulty() {
        OptionalInt difficulty;
        do {
            difficulty = input.askForNumber("ENTER DIFFICULTY (minimum " + MINIMUM_DIFFICULTY + "):");
        } while (difficulty.isPresent() && difficulty.getAsInt() < MINIMUM_DIFFICULTY);

        return difficulty;
    }
}
```

#### HiddenWeapon.java

```java
import java.util.Random;

// The robots' secret weapon, hidden somewhere on a grid of size x size.
public class HiddenWeapon {
    private final int x;
    private final int y;

    private HiddenWeapon(int x, int y) {
        this.x = x;
        this.y = y;
    }

    public static HiddenWeapon hideIn(int size, Random random) {
        return new HiddenWeapon(random.nextInt(size) + 1, random.nextInt(size) + 1);
    }

    public ShotResult fireAt(int guessX, int guessY) {
        double distance = Math.sqrt(Math.pow(x - guessX, 2) + Math.pow(y - guessY, 2));

        if (distance == 0) return ShotResult.DESTROYED;
        return distance <= 3 ? ShotResult.CLOSE : ShotResult.NOT_EVEN_CLOSE;
    }
}
```

#### ShotResult.java

```java
public enum ShotResult {
    DESTROYED,
    CLOSE,         // Within 3 squares
    NOT_EVEN_CLOSE
}
```

#### PlayerInput.java

```java
import java.util.OptionalInt;

// The game only needs "ask for a whole number". Where it comes from
// (keyboard, test, a robot spy) is somebody else's problem.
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
                System.out.println("Please enter a whole number.");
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

// Asks until it gets a whole number. Returns nothing when there is no more input.
std::optional<int> readNumber(const std::string& prompt) {
    std::string line;
    while (true) {
        std::cout << prompt;
        if (!std::getline(std::cin, line)) return std::nullopt;
        try {
            size_t used = 0;
            int number = std::stoi(line, &used);
            if (used == line.size()) return number;
        } catch (...) {
            // Not a number: ask again
        }
        std::cout << "Please enter a whole number." << std::endl;
    }
}

int main() {
    std::cout << "SECRET WEAPON" << std::endl;

    std::optional<int> difficulty = readNumber("ENTER DIFFICULTY (minimum 4): ");
    while (difficulty && *difficulty < 4) {
        difficulty = readNumber("ENTER DIFFICULTY (minimum 4): ");
    }
    if (!difficulty) return 0; // No more input: give up quietly

    srand(time(0));
    int targetX = rand() % *difficulty + 1;
    int targetY = rand() % *difficulty + 1;

    for (int g = 1; g <= *difficulty + 5; g++) {
        std::optional<int> guessX = readNumber("GUESS X: ");
        if (!guessX) return 0;
        std::optional<int> guessY = readNumber("GUESS Y: ");
        if (!guessY) return 0;

        double distance = std::sqrt(std::pow(targetX - *guessX, 2) + std::pow(targetY - *guessY, 2));

        if (distance == 0) {
            std::cout << "YOU DESTROYED IT IN " << g << " GOES!" << std::endl;
            return 0;
        } else if (distance <= 3) {
            std::cout << "CLOSE" << std::endl;
        } else {
            std::cout << "NOT EVEN CLOSE" << std::endl;
        }
    }

    std::cout << "THE ROBOTS HAVE SEEN YOU - AGGHHHHH....." << std::endl;
    return 0;
}
```

</details>

## Explanation

- The game generates random X and Y coordinates for a target based on the chosen difficulty level.
- The player must guess the coordinates, with feedback given based on how close the guess is.
- The distance is calculated using the Pythagorean theorem.
- The game ends when the player guesses correctly or runs out of attempts.

## Challenges

1. **Scoring System**:
   - Award 1 point for each close guess.
   - Award 10 points for a direct hit.
2. **Increase Difficulty**:
   - Decrease the "close" threshold to make the game harder.
3. **Add Features**:
   - Introduce multiple targets.
   - Add a timer to limit how long players have to make guesses.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Battlegames](./).
