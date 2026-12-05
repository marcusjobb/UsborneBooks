# Evil Alien

**Book**: _[Computer Spacegames](https://drive.google.com/file/d/0Bxv0SsvibDMTNlMwTi1PTlVxc2M/view?resourcekey=0-kaU6eyAmIVhT3_H8RkHfHA)_  

**Author**: [Usborne Publishing](https://usborne.com/)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

Somewhere in the deepest, blackest space lurks Elron, the Evil Alien. You have managed to deactivate all but his short-range weapons, but he can still make his ship invisible. Elron hides somewhere within a three-dimensional grid displayed on your screen. You have four space bombs and must guess his position to blast him out of space before he captures you. Can you succeed?

## Pseudocode

```plaintext
START
   INITIALIZE grid size and attempts
   RANDOMIZE alien's X, Y, and D positions
   LOOP for allowed attempts
      GET player's guess for X, Y, and D
      IF guess matches alien's position THEN
         PRINT success message
         EXIT
      ELSE
         GIVE directional feedback (NORTH, SOUTH, etc.)
         GIVE distance feedback (TOO FAR or NOT FAR ENOUGH)
   END LOOP
   PRINT failure message if unsuccessful
END
```

## Flowchart

```mermaid
flowchart TD
    Start[Start] --> Init["Initialize grid size and attempts"]
    Init --> Randomize["Randomize alien's X, Y, and D positions"]
    Randomize --> AttemptsLoop["For each allowed attempt"]
    AttemptsLoop --> PlayerGuess["Get player's X, Y, D guesses"]
    PlayerGuess --> CheckMatch["Does guess match alien's position?"]
    CheckMatch -->|Yes| Success["Print success message"]
    CheckMatch -->|No| Feedback["Give directional and distance feedback"]
    Feedback --> AttemptsLoop
    AttemptsLoop -->|After all attempts| Failure["Print failure message"]
    Success --> End["End"]
    Failure --> End
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
5 CLS
10 PRINT "EVIL ALIEN"
20 LET S=10
30 LET G=4
40 LET X=INT(RND*S)
50 LET Y=INT(RND*S)
60 LET D=INT(RND*S)
70 FOR I=1 TO G
80 PRINT "X POSITION (0 TO 9)?"
85 INPUT X1
90 PRINT "Y POSITION (0 TO 9)?"
100 INPUT Y1
110 PRINT "DISTANCE (0 TO 9)?"
120 INPUT D1
130 IF X=X1 AND Y=Y1 AND D=D1 THEN GOTO 300
140 PRINT "SHOT WAS ";
150 IF Y1>Y THEN PRINT "NORTH";
160 IF Y1<Y THEN PRINT "SOUTH";
170 IF X1>X THEN PRINT "EAST";
180 IF X1<X THEN PRINT "WEST";
190 PRINT
200 IF D1>D THEN PRINT "TOO FAR"
210 IF D1<D THEN PRINT "NOT FAR ENOUGH"
220 NEXT I
230 PRINT "YOUR TIME HAS RUN OUT!!"
240 STOP
300 PRINT "*BOOM* YOU GOT HIM!"
310 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;

class EvilAlien
{
    static void Main()
    {
        Random rnd = new Random();
        int gridSize = 10;
        int attempts = 4;
        int alienX = rnd.Next(0, gridSize);
        int alienY = rnd.Next(0, gridSize);
        int alienD = rnd.Next(0, gridSize);

        Console.WriteLine("EVIL ALIEN");

        for (int i = 0; i < attempts; i++)
        {
            int? playerX = ReadNumber("X POSITION (0 TO 9)? ");
            if (playerX is null) return; // No more input: give up quietly
            int? playerY = ReadNumber("Y POSITION (0 TO 9)? ");
            if (playerY is null) return;
            int? playerD = ReadNumber("DISTANCE (0 TO 9)? ");
            if (playerD is null) return;

            if (playerX == alienX && playerY == alienY && playerD == alienD)
            {
                Console.WriteLine("*BOOM* YOU GOT HIM!");
                return;
            }

            // The directions are written together, like the book: NORTHEAST, SOUTHWEST...
            Console.Write("SHOT WAS ");
            if (playerY > alienY) Console.Write("NORTH");
            if (playerY < alienY) Console.Write("SOUTH");
            if (playerX > alienX) Console.Write("EAST");
            if (playerX < alienX) Console.Write("WEST");
            Console.WriteLine();

            if (playerD > alienD)
                Console.WriteLine("TOO FAR");
            if (playerD < alienD)
                Console.WriteLine("NOT FAR ENOUGH");
        }

        Console.WriteLine("YOUR TIME HAS RUN OUT!!");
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

The same game, rebuilt with one class per file. The `Alien` keeps its hiding place to itself and only answers each `Shot` with a `ShotReport`: hit, or which way you missed and whether you were too far. `AlienHunt` counts the four bombs, and the keyboard hides behind `IPlayerInput`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same hiding place.

#### Program.cs

```csharp
// Pick a seed to replay the same hiding place: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new AlienHunt(Alien.HideSomewhere(random), new ConsoleInput());
game.Run();
```

#### AlienHunt.cs

```csharp
// The game loop: four space bombs to find the alien before time runs out.
public class AlienHunt(Alien alien, IPlayerInput input)
{
    private const int Bombs = 4;

    public void Run()
    {
        Console.WriteLine("EVIL ALIEN");

        for (int bomb = 1; bomb <= Bombs; bomb++)
        {
            Shot? shot = AimBomb();
            if (shot is null) return; // No more input: give up quietly

            ShotReport report = alien.TakeShot(shot);

            if (report.IsHit)
            {
                Console.WriteLine("*BOOM* YOU GOT HIM!");
                return;
            }

            Console.WriteLine($"SHOT WAS {report.Direction}");
            if (report.Distance == DistanceHint.TooFar) Console.WriteLine("TOO FAR");
            if (report.Distance == DistanceHint.NotFarEnough) Console.WriteLine("NOT FAR ENOUGH");
        }

        Console.WriteLine("YOUR TIME HAS RUN OUT!!");
    }

    private Shot? AimBomb()
    {
        int? x = input.AskForNumber("X POSITION (0 TO 9)? ");
        if (x is null) return null;
        int? y = input.AskForNumber("Y POSITION (0 TO 9)? ");
        if (y is null) return null;
        int? distance = input.AskForNumber("DISTANCE (0 TO 9)? ");
        if (distance is null) return null;

        return new Shot(x.Value, y.Value, distance.Value);
    }
}
```

#### Alien.cs

```csharp
// Elron the Evil Alien, hiding somewhere in a 10 x 10 x 10 grid of space.
public class Alien
{
    private const int GridSize = 10;
    private readonly Shot hidingPlace;

    private Alien(Shot hidingPlace)
    {
        this.hidingPlace = hidingPlace;
    }

    public static Alien HideSomewhere(Random random) =>
        new(new Shot(random.Next(GridSize), random.Next(GridSize), random.Next(GridSize)));

    public ShotReport TakeShot(Shot shot)
    {
        if (shot == hidingPlace)
            return new ShotReport(true, "", DistanceHint.Right);

        // Written together, like the book: NORTHEAST, SOUTHWEST...
        string direction =
            (shot.Y > hidingPlace.Y ? "NORTH" : shot.Y < hidingPlace.Y ? "SOUTH" : "") +
            (shot.X > hidingPlace.X ? "EAST" : shot.X < hidingPlace.X ? "WEST" : "");

        DistanceHint distanceHint = shot.Distance > hidingPlace.Distance ? DistanceHint.TooFar
                    : shot.Distance < hidingPlace.Distance ? DistanceHint.NotFarEnough
                    : DistanceHint.Right;

        return new ShotReport(false, direction, distanceHint);
    }
}
```

#### Shot.cs

```csharp
// Where a space bomb is aimed: across, up and how far out into space.
public record Shot(int X, int Y, int Distance);
```

#### ShotReport.cs

```csharp
// What the ship's computer says about a shot that missed.
public record ShotReport(bool IsHit, string Direction, DistanceHint Distance);
```

#### DistanceHint.cs

```csharp
public enum DistanceHint
{
    Right,
    TooFar,
    NotFarEnough,
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "give me a number". Where it comes from
// (keyboard, test, a trembling gunner) is somebody else's problem.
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


def main():
    grid_size = 10
    attempts = 4
    alien_x = random.randint(0, grid_size - 1)
    alien_y = random.randint(0, grid_size - 1)
    alien_d = random.randint(0, grid_size - 1)

    print("EVIL ALIEN")

    for _ in range(attempts):
        player_x = read_number("X POSITION (0 TO 9)? ")
        if player_x is None:
            return  # No more input: give up quietly
        player_y = read_number("Y POSITION (0 TO 9)? ")
        if player_y is None:
            return
        player_d = read_number("DISTANCE (0 TO 9)? ")
        if player_d is None:
            return

        if player_x == alien_x and player_y == alien_y and player_d == alien_d:
            print("*BOOM* YOU GOT HIM!")
            return

        # The directions are written together, like the book: NORTHEAST, SOUTHWEST...
        print("SHOT WAS ", end="")
        if player_y > alien_y:
            print("NORTH", end="")
        if player_y < alien_y:
            print("SOUTH", end="")
        if player_x > alien_x:
            print("EAST", end="")
        if player_x < alien_x:
            print("WEST", end="")
        print()

        if player_d > alien_d:
            print("TOO FAR")
        if player_d < alien_d:
            print("NOT FAR ENOUGH")

    print("YOUR TIME HAS RUN OUT!!")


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

public class EvilAlien {
    private static final Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        Random rnd = new Random();
        int gridSize = 10;
        int attempts = 4;
        int alienX = rnd.nextInt(gridSize);
        int alienY = rnd.nextInt(gridSize);
        int alienD = rnd.nextInt(gridSize);

        System.out.println("EVIL ALIEN");

        for (int i = 0; i < attempts; i++) {
            Integer playerX = readNumber("X POSITION (0 TO 9)? ");
            if (playerX == null) return; // No more input: give up quietly
            Integer playerY = readNumber("Y POSITION (0 TO 9)? ");
            if (playerY == null) return;
            Integer playerD = readNumber("DISTANCE (0 TO 9)? ");
            if (playerD == null) return;

            if (playerX == alienX && playerY == alienY && playerD == alienD) {
                System.out.println("*BOOM* YOU GOT HIM!");
                return;
            }

            // The directions are written together, like the book: NORTHEAST, SOUTHWEST...
            System.out.print("SHOT WAS ");
            if (playerY > alienY) System.out.print("NORTH");
            if (playerY < alienY) System.out.print("SOUTH");
            if (playerX > alienX) System.out.print("EAST");
            if (playerX < alienX) System.out.print("WEST");
            System.out.println();

            if (playerD > alienD)
                System.out.println("TOO FAR");
            if (playerD < alienD)
                System.out.println("NOT FAR ENOUGH");
        }

        System.out.println("YOUR TIME HAS RUN OUT!!");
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

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same hiding place.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same hiding place: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        AlienHunt game = new AlienHunt(Alien.hideSomewhere(random), new ConsoleInput());
        game.run();
    }
}
```

#### AlienHunt.java

```java
import java.util.Optional;
import java.util.OptionalInt;

// The game loop: four space bombs to find the alien before time runs out.
public class AlienHunt {
    private static final int BOMBS = 4;

    private final Alien alien;
    private final PlayerInput input;

    public AlienHunt(Alien alien, PlayerInput input) {
        this.alien = alien;
        this.input = input;
    }

    public void run() {
        System.out.println("EVIL ALIEN");

        for (int bomb = 1; bomb <= BOMBS; bomb++) {
            Optional<Shot> shot = aimBomb();
            if (shot.isEmpty()) return; // No more input: give up quietly

            ShotReport report = alien.takeShot(shot.get());

            if (report.isHit()) {
                System.out.println("*BOOM* YOU GOT HIM!");
                return;
            }

            System.out.println("SHOT WAS " + report.direction());
            if (report.distance() == DistanceHint.TOO_FAR) System.out.println("TOO FAR");
            if (report.distance() == DistanceHint.NOT_FAR_ENOUGH) System.out.println("NOT FAR ENOUGH");
        }

        System.out.println("YOUR TIME HAS RUN OUT!!");
    }

    private Optional<Shot> aimBomb() {
        OptionalInt x = input.askForNumber("X POSITION (0 TO 9)? ");
        if (x.isEmpty()) return Optional.empty();
        OptionalInt y = input.askForNumber("Y POSITION (0 TO 9)? ");
        if (y.isEmpty()) return Optional.empty();
        OptionalInt distance = input.askForNumber("DISTANCE (0 TO 9)? ");
        if (distance.isEmpty()) return Optional.empty();

        return Optional.of(new Shot(x.getAsInt(), y.getAsInt(), distance.getAsInt()));
    }
}
```

#### Alien.java

```java
import java.util.Random;

// Elron the Evil Alien, hiding somewhere in a 10 x 10 x 10 grid of space.
public class Alien {
    private static final int GRID_SIZE = 10;
    private final Shot hidingPlace;

    private Alien(Shot hidingPlace) {
        this.hidingPlace = hidingPlace;
    }

    public static Alien hideSomewhere(Random random) {
        return new Alien(new Shot(random.nextInt(GRID_SIZE), random.nextInt(GRID_SIZE), random.nextInt(GRID_SIZE)));
    }

    public ShotReport takeShot(Shot shot) {
        if (shot.equals(hidingPlace))
            return new ShotReport(true, "", DistanceHint.RIGHT);

        // Written together, like the book: NORTHEAST, SOUTHWEST...
        String direction =
                (shot.y() > hidingPlace.y() ? "NORTH" : shot.y() < hidingPlace.y() ? "SOUTH" : "") +
                (shot.x() > hidingPlace.x() ? "EAST" : shot.x() < hidingPlace.x() ? "WEST" : "");

        DistanceHint distanceHint = shot.distance() > hidingPlace.distance() ? DistanceHint.TOO_FAR
                : shot.distance() < hidingPlace.distance() ? DistanceHint.NOT_FAR_ENOUGH
                : DistanceHint.RIGHT;

        return new ShotReport(false, direction, distanceHint);
    }
}
```

#### Shot.java

```java
// Where a space bomb is aimed: across, up and how far out into space.
public record Shot(int x, int y, int distance) {
}
```

#### ShotReport.java

```java
// What the ship's computer says about a shot that missed.
public record ShotReport(boolean isHit, String direction, DistanceHint distance) {
}
```

#### DistanceHint.java

```java
public enum DistanceHint {
    RIGHT,
    TOO_FAR,
    NOT_FAR_ENOUGH
}
```

#### PlayerInput.java

```java
import java.util.OptionalInt;

// The game only needs "give me a number". Where it comes from
// (keyboard, test, a trembling gunner) is somebody else's problem.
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
    int gridSize = 10;
    int attempts = 4;
    int alienX = rand() % gridSize;
    int alienY = rand() % gridSize;
    int alienD = rand() % gridSize;

    cout << "EVIL ALIEN" << endl;

    for (int i = 0; i < attempts; i++) {
        optional<int> playerX = readNumber("X POSITION (0 TO 9)? ");
        if (!playerX) return 0; // No more input: give up quietly
        optional<int> playerY = readNumber("Y POSITION (0 TO 9)? ");
        if (!playerY) return 0;
        optional<int> playerD = readNumber("DISTANCE (0 TO 9)? ");
        if (!playerD) return 0;

        if (*playerX == alienX && *playerY == alienY && *playerD == alienD) {
            cout << "*BOOM* YOU GOT HIM!" << endl;
            return 0;
        }

        // The directions are written together, like the book: NORTHEAST, SOUTHWEST...
        cout << "SHOT WAS ";
        if (*playerY > alienY) cout << "NORTH";
        if (*playerY < alienY) cout << "SOUTH";
        if (*playerX > alienX) cout << "EAST";
        if (*playerX < alienX) cout << "WEST";
        cout << endl;

        if (*playerD > alienD) cout << "TOO FAR" << endl;
        if (*playerD < alienD) cout << "NOT FAR ENOUGH" << endl;
    }

    cout << "YOUR TIME HAS RUN OUT!!" << endl;
    return 0;
}
```

</details>

## Explanation

In Evil Alien, the player guesses the coordinates (X, Y) and distance (D) of Elron's hidden ship within a grid. The program provides directional feedback (e.g., "NORTH") and distance feedback (e.g., "TOO FAR") to help the player refine their guesses. The player has limited attempts to find and destroy Elron.

The directions are printed together, so a miss can read `SHOT WAS NORTHEAST`. Four bombs is exactly enough if you halve the range each time: with 10 possible values on each axis, a guess in the middle always narrows it down in four shots.

## Challenges

1. **Grid Size**: Increase or decrease the grid size to adjust difficulty.
2. **Attempt Limit**: Allow the player to choose a custom number of attempts.
3. **Replayability**: Add an option to restart the game after winning or losing.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spacegames](./).

